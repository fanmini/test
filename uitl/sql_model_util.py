from contextlib import contextmanager
from typing import Type, TypeVar, Optional, List, Generator, Any
from sqlmodel import SQLModel, Session, create_engine, select
from sqlalchemy.pool import QueuePool
from urllib.parse import quote_plus
import re

T = TypeVar("T", bound=SQLModel)

class MySQLDB:
    """极简 MySQL 管理器"""

    def __init__(
        self,
        db_name: str = "new_hope_test",
        host: str = "localhost",
        port: int = 3306,
        user: str = "root",
        password: str = "root",
        echo: bool = False,  # 开发时可设为 True 查看 SQL
        pool_size: int = 10,
        reset_on_init: bool = False
    ):
        # 1. 安全校验
        if not re.match(r"^[a-zA-Z0-9_]{1,64}$", db_name):
            raise ValueError(f"非法数据库名: {db_name}")

        safe_pass = quote_plus(password)
        # 2. 构建 URL (强制 utf8mb4)
        self.url = (
            f"mysql+pymysql://{user}:{safe_pass}@{host}:{port}/{db_name}"
            f"?charset=utf8mb4"
        )

        # 3. 创建引擎 (开启预检防断开)
        self.engine = create_engine(
            self.url,
            poolclass=QueuePool,
            pool_size=pool_size,
            max_overflow=20,
            pool_pre_ping=True,
            pool_recycle=3600,
            echo=echo,
            connect_args={
                "charset": "utf8mb4",
                # "init_command": "SET time_zone = '+00:00'"  <-- 彻底移除
            }

        )

        # 4. 初始化策略
        if reset_on_init:
            self.reset_db()
        else:
            self.init_db()

    def init_db(self) -> None:
        """自动创建数据库(如果不存在)并创建所有表"""
        # 技巧：先尝试连接不带库名的 URL 来创建库，如果失败则忽略(假设已存在)
        base_url = self.url.split('/')[::-1][1] + '/' # 去掉最后的 db_name
        try:
            temp_engine = create_engine(base_url, pool_pre_ping=True)
            with temp_engine.connect() as conn:
                conn.execute(f"CREATE DATABASE IF NOT EXISTS `{self.url.split('/')[-1].split('?')[0]}` CHARACTER SET utf8mb4")
                conn.commit()
            temp_engine.dispose()
        except Exception:
            pass # 忽略权限错误或已存在错误，继续下一步

        # 创建表
        SQLModel.metadata.create_all(self.engine)

    def reset_db(self) -> None:
        """🔥 开发神器：删除所有表并重新创建 (数据全清!)"""
        print("⚠️ 正在重置数据库... 所有数据将被清除!")
        # 1. 删除所有表
        SQLModel.metadata.drop_all(self.engine)
        # 2. 重新创建
        SQLModel.metadata.create_all(self.engine)
        print("✅ 数据库重置完成!")

    @contextmanager
    def session(self) -> Generator[Session, None, None]:
        """获取会话上下文 (自动提交/回滚/关闭)"""
        session = Session(self.engine, expire_on_commit=False)
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    # ========== 高频 CRUD 操作 ==========

    def add(self, obj: SQLModel) -> SQLModel:
        """新增单个对象"""
        with self.session() as s:
            if obj.id is None:
                s.add(obj)
            else:
                obj = s.merge(obj)
            s.flush()
            return obj

    def bulk_add(self, objs: List[SQLModel]) -> int:
        """批量新增"""
        if not objs: return 0
        with self.session() as s:
            # 使用 add_all 比 bulk_insert_mappings 更符合 SQLModel 习惯且能处理关系
            s.add_all(objs)
            # 注意：bulk_save_objects 更快但不触发验证和事件，这里用标准 add_all 保证数据安全
            return len(objs)

    def get(self, model: Type[T], obj_id: Any) -> Optional[T]:
        """根据 ID 查询"""
        with self.session() as s:
            return s.get(model, obj_id)

    def query(
            self,
            model: Type[T],
            limit: Optional[int] = None,
            offset: int = 0,
            **filters
    ) -> List[T]:
        with self.session() as s:
            stmt = select(model)

            # 动态构建 WHERE 子句
            for key, value in filters.items():
                if not hasattr(model, key):
                    raise AttributeError(f"模型 {model.__name__} 没有字段 '{key}'")

                column = getattr(model, key)
                # 默认使用等于号 (==)
                # 如果需要 LIKE 或 > < 等复杂操作，建议还是用 exec_sql 或扩展此方法
                stmt = stmt.where(column == value)

            # 应用分页
            stmt = stmt.offset(offset)
            if limit:
                stmt = stmt.limit(limit)

            result = s.exec(stmt)
            return result.all()

    def list(self, model: Type[T], limit: Optional[int] = None, offset: int = 0) -> List[T]:
        """查询列表 (支持分页)"""
        with self.session() as s:
            stmt = select(model).offset(offset)
            if limit:
                stmt = stmt.limit(limit)
            return s.exec(stmt).all()

    def delete(self, model: Type[T], obj_id: Any) -> bool:
        """根据 ID 删除"""
        with self.session() as s:
            obj = s.get(model, obj_id)
            if not obj:
                return False
            s.delete(obj)
            return True

    def update(self, obj: SQLModel, update_data: dict) -> SQLModel:
        with self.session() as s:
            persistent_obj = s.merge(obj)
            for key, value in update_data.items():
                if hasattr(persistent_obj, key):
                    setattr(persistent_obj, key, value)
            s.flush()
            return persistent_obj

    def exec_sql(self, statement: str, params: dict = None):
        """执行原生 SQL (仅在极端复杂查询时使用)"""
        from sqlalchemy import text
        with self.session() as s:
            result = s.exec(text(statement), params or {})
            return result.all()

    def close(self):
        """关闭连接池"""
        self.engine.dispose()