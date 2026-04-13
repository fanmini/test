import os
import time
import yaml
import threading
from typing import Optional, List, Dict, Generator, Any
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from openai import OpenAI


# ==========================================
# 第一部分：热更新配置管理器 (Config Manager)
# ==========================================

class ConfigChangeHandler(FileSystemEventHandler):
    def __init__(self, config_manager):
        self.config_manager = config_manager

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith(('.yaml', '.yml', '.json')):
            print(f"[Config] 检测到配置文件变更: {event.src_path}, 正在重载...")
            self.config_manager.load_config()


class DeepSeekConfigManager:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, config_path: Optional[str] = None):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self, config_path: Optional[str] = None):
        if self._initialized:
            return

        self.config_path = config_path or os.getenv("DEEPSEEK_CONFIG_PATH", "deepseek_config.yaml")
        self.config_data = {}
        self.observer = None
        self._load_lock = threading.Lock()

        # 初始加载
        self.load_config()

        # 启动文件监听
        self._start_watcher()

        self._initialized = True

    def load_config(self):
        """加载或重载配置文件"""
        if not os.path.exists(self.config_path):
            print(f"[Config] 警告: 配置文件 {self.config_path} 不存在，使用默认空配置。")
            self.config_data = {}
            return

        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                if self.config_path.endswith('.json'):
                    import json
                    new_data = json.load(f)
                else:
                    new_data = yaml.safe_load(f)

            with self._load_lock:
                self.config_data = new_data
            print("[Config] 配置加载成功。")
        except Exception as e:
            print(f"[Config] 加载配置失败: {e}")

    def _start_watcher(self):
        """启动后台线程监听文件变化"""
        if not os.path.exists(self.config_path):
            # 如果文件不存在，尝试监听其所在目录以便捕捉创建事件
            watch_path = str(Path(self.config_path).parent)
        else:
            watch_path = str(Path(self.config_path).parent)

        event_handler = ConfigChangeHandler(self)
        self.observer = Observer()
        self.observer.schedule(event_handler, path=watch_path, recursive=False)
        self.observer.start()

    def get(self, key: str, default: Any = None) -> Any:
        """安全获取配置项，支持嵌套键 (如 'request_defaults.temperature')"""
        keys = key.split('.')
        data = self.config_data
        try:
            for k in keys:
                data = data[k]
            return data
        except (KeyError, TypeError):
            return default


# ==========================================
# 第二部分：改造后的 DeepSeekClient
# ==========================================

class DeepSeekClient:
    DEFAULT_BASE_URL = "https://api.deepseek.com"
    DEFAULT_MODEL = "deepseek-reasoner"

    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None,
                 base_url: Optional[str] = None, config_path: Optional[str] = None):
        """
        初始化客户端。
        :param api_key: DeepSeek API Key (若不传则读取 DEEPSEEK_API_KEY 环境变量)
        :param model: 默认使用的模型名称 (优先级: 参数 > 配置文件 > 类默认值)
        :param base_url: API 基础地址 (优先级: 参数 > 配置文件 > 类默认值)
        :param config_path: 配置文件路径。若提供，则启用热更新模式。
        """
        # 1. 处理 API Key (必须立即确定，不能热更，因为涉及客户端初始化)
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError("DeepSeek API Key 未提供，请传入参数或设置 DEEPSEEK_API_KEY 环境变量")

        # 2. 初始化配置管理器 (如果提供了 config_path)
        self.config_manager = None
        if config_path:
            self.config_manager = DeepSeekConfigManager(config_path)
            print(f"[Client] 已启用热更新配置模式: {config_path}")
        else:
            # 如果没有配置文件，使用传统静态参数
            self.static_model = model or self.DEFAULT_MODEL
            self.static_base_url = base_url or self.DEFAULT_BASE_URL
            # 静态默认参数
            self.static_temp = 0.7
            print("[Client] 运行在传统静态模式。")

        # 3. 初始化 OpenAI 客户端基础信息
        # 注意：base_url 通常在初始化时固定，但如果需要热更 base_url，
        # 则需要每次请求都重新实例化 client 或者使用更复杂的代理模式。
        # 为了性能和稳定性，这里假设 base_url 不常变，或者仅在 init 时确定。
        # 如果必须热更 base_url，请在每次调用前重新创建 self.client

        initial_base_url = base_url
        if not initial_base_url:
            if self.config_manager:
                initial_base_url = self.config_manager.get('base_url', self.DEFAULT_BASE_URL)
            else:
                initial_base_url = self.DEFAULT_BASE_URL

        self.base_url = initial_base_url

        # 初始化底层 client
        self._init_openai_client()

    def _init_openai_client(self):
        """内部方法：重建 OpenAI 客户端实例"""
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            timeout=float(self._get_current_timeout())
        )

    def _get_current_timeout(self) -> float:
        """获取当前有效的超时时间"""
        if self.config_manager:
            return self.config_manager.get('timeout', 60.0)
        return 60.0

    def _resolve_model(self, override_model: Optional[str]) -> str:
        """解析最终使用的模型名称"""
        # 优先级：函数调用参数 > 构造函数参数(仅静态模式) > 配置文件 > 类默认值
        if override_model:
            return override_model

        if self.config_manager:
            # 热更新模式：每次从配置读取
            cfg_model = self.config_manager.get('default_model')
            if cfg_model:
                return cfg_model
            # 如果配置文件没写，回退到类默认
            return self.DEFAULT_MODEL
        else:
            # 静态模式
            return self.static_model

    def _get_request_params(self, temperature: Optional[float] = None) -> Dict[str, Any]:
        """构建请求参数字典，支持热更新"""
        params = {}

        # 温度参数处理
        if temperature is not None:
            params['temperature'] = temperature
        elif self.config_manager:
            # 从配置读取
            cfg_temp = self.config_manager.get('request_defaults.temperature')
            if cfg_temp is not None:
                params['temperature'] = cfg_temp
            else:
                params['temperature'] = 0.7  # 硬编码兜底
        else:
            params['temperature'] = self.static_temp

        # 其他可热更参数 (如果配置文件中有)
        if self.config_manager:
            for key in ['top_p', 'max_tokens', 'frequency_penalty', 'presence_penalty']:
                val = self.config_manager.get(f'request_defaults.{key}')
                if val is not None:
                    params[key] = val

        return params

    def chat(self, messages: List[Dict[str, str]], model: Optional[str] = None,
             temperature: Optional[float] = None) -> str:
        """
        发送普通对话请求。
        参数优先级：传入参数 > 配置文件(热更) > 默认值
        """
        # 如果开启了配置热更且 timeout 可能变化，这里可以选择是否重连 client
        # 为简单起见，我们假设 timeout 变化不影响已建立的连接太久，或者在下次长请求时生效
        # 如果需要严格热更 timeout，可以在这里检查并 self._init_openai_client()

        current_model = self._resolve_model(model)
        request_params = self._get_request_params(temperature)

        try:
            # 动态更新 client 的 timeout (如果需要严格热更 timeout)
            # 这里做一个简单的检查，如果配置变了，重建 client 以应用新 timeout
            expected_timeout = self._get_current_timeout()
            if self.client.timeout != expected_timeout:
                self._init_openai_client()

            response = self.client.chat.completions.create(
                model=current_model,
                messages=messages,
                stream=False,
                **request_params
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"DeepSeek 请求失败: {str(e)}")

    def chat_stream(self, messages: List[Dict[str, str]], model: Optional[str] = None,
                    temperature: Optional[float] = None) -> Generator[str, None, None]:
        """
        发送流式对话请求。
        """
        current_model = self._resolve_model(model)
        request_params = self._get_request_params(temperature)

        stream = None
        try:
            # 同样检查 timeout
            expected_timeout = self._get_current_timeout()
            if self.client.timeout != expected_timeout:
                self._init_openai_client()

            stream = self.client.chat.completions.create(
                model=current_model,
                messages=messages,
                stream=True,
                **request_params
            )

            for chunk in stream:
                if chunk.choices and len(chunk.choices) > 0 and chunk.choices[0].delta.content is not None:
                    yield chunk.choices[0].delta.content

        except Exception as e:
            raise RuntimeError(f"DeepSeek 流式请求失败: {str(e)}")
        finally:
            if stream is not None:
                try:
                    stream.close()
                except:
                    pass
