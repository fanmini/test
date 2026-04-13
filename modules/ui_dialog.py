from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QWidget, QFormLayout, QComboBox, QSpinBox,
    QLineEdit, QTextEdit, QCheckBox, QGroupBox, QScrollArea,
    QListWidget, QListWidgetItem, QMessageBox, QSizePolicy, QGridLayout, QAbstractItemView
)
from PyQt6.QtCore import Qt, pyqtSignal

# ==================== 暗色主题样式常量 ====================

class DarkStyles:
    BG_MAIN = "#1e1e2f"
    BG_SECONDARY = "#27293d"
    BG_INPUT = "#2b2d42"
    TEXT_MAIN = "#e1e1e6"
    TEXT_MUTED = "#a0a0a0"
    ACCENT_START = "#667eea"
    ACCENT_END = "#764ba2"
    BORDER = "#444c61"
    SUCCESS = "#00f2c3"
    DANGER = "#fd5d93"
    BORDER_COLOR = "#4a4a55"
    PRIMARY_COLOR = "#3b82f6"  # 蓝色，或者您喜欢的任何主题色
    PRIMARY_HOVER = "#2563eb"  # 鼠标悬停时的主题色
    HOVER_COLOR = "#3f3f4f"

    COMBO_BOX = f"""
        QComboBox {{
            border: 1px solid {BORDER};
            border-radius: 4px;
            padding: 6px;
            background: {BG_INPUT};
            color: {TEXT_MAIN};
        }}
        QComboBox:hover {{
            border-color: {ACCENT_START};
        }}
        QComboBox:focus {{
            border-color: {ACCENT_START};
            outline: none;
        }}
        QComboBox::drop-down {{
            border: none;
            width: 20px;
        }}
        QComboBox QAbstractItemView {{
            background: {BG_SECONDARY};
            color: {TEXT_MAIN};
            border: 1px solid {BORDER};
            selection-background-color: {ACCENT_START};
        }}
    """

    LINE_EDIT = f"""
        QLineEdit {{
            border: 1px solid {BORDER};
            border-radius: 6px;
            padding: 8px;
            font-size: 13px;
            background-color: {BG_INPUT};
            color: {TEXT_MAIN};
        }}
        QLineEdit:focus {{
            border-color: {ACCENT_START};
            outline: 0;
        }}
        QLineEdit:disabled {{
            background-color: #1a1a25;
            color: {TEXT_MUTED};
        }}
    """

    TEXT_EDIT = f"""
        QTextEdit {{
            border: 1px solid {BORDER};
            border-radius: 6px;
            padding: 8px;
            font-size: 13px;
            background-color: {BG_INPUT};
            color: {TEXT_MAIN};
        }}
        QTextEdit:focus {{
            border-color: {ACCENT_START};
            outline: 0;
        }}
    """

    SPIN_BOX = f"""
        QSpinBox {{
            border: 1px solid {BORDER};
            border-radius: 6px;
            padding: 6px;
            background-color: {BG_INPUT};
            color: {TEXT_MAIN};
        }}
        QSpinBox::up-button, QSpinBox::down-button {{
            background: transparent;
            border: none;
            width: 15px;
        }}
        QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
            background: {BORDER};
        }}
    """

    GROUP_BOX = f"""
        QGroupBox {{
            font-weight: bold;
            font-size: 14px;
            color: {TEXT_MAIN};
            border: 1px solid {BORDER};
            border-radius: 8px;
            margin-top: 12px;
            padding-top: 15px;
            background-color: {BG_SECONDARY};
        }}
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 8px;
            color: {ACCENT_START};
        }}
    """

    SLIDER_GROOVE = f"""
        QSlider::groove:horizontal {{
            background: {BORDER};
            height: 6px;
            border-radius: 3px;
        }}
        QSlider::handle:horizontal {{
            background: {ACCENT_START};
            width: 18px;
            height: 18px;
            margin: -6px 0;
            border-radius: 9px;
        }}
        QSlider::handle:horizontal:hover {{
            background: #5a6fd8;
        }}
    """

    BUTTON_PRIMARY = f"""
        QPushButton {{
            background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0,
                stop: 0 {ACCENT_START}, stop: 1 {ACCENT_END});
            color: white;
            border: none;
            border-radius: 6px;
            font-weight: bold;
            padding: 8px 16px;
        }}
        QPushButton:hover {{
            opacity: 0.9;
        }}
        QPushButton:pressed {{
            opacity: 0.8;
        }}
    """

    BUTTON_SECONDARY = f"""
        QPushButton {{
            background-color: {BG_INPUT};
            color: {TEXT_MAIN};
            border: 1px solid {BORDER};
            border-radius: 6px;
            font-weight: 500;
            padding: 6px 12px;
        }}
        QPushButton:hover {{
            background-color: {BORDER};
        }}
    """

    BUTTON_DANGER = f"""
        QPushButton {{
            background-color: transparent;
            color: {DANGER};
            border: 1px solid {DANGER};
            border-radius: 6px;
            font-weight: 500;
            padding: 6px 12px;
        }}
        QPushButton:hover {{
            background-color: {DANGER};
            color: white;
        }}
    """

    LIST_WIDGET = f"""
        QListWidget {{
            background-color: {BG_INPUT};
            color: {TEXT_MAIN};
            border: 1px solid {BORDER};
            border-radius: 6px;
            outline: none;
        }}
        QListWidget::item {{
            padding: 10px;
            border-bottom: 1px solid {BORDER};
        }}
        QListWidget::item:selected {{
            background-color: {ACCENT_START};
            color: white;
            border-radius: 4px;
        }}
        QListWidget::item:hover {{
            background-color: {BORDER};
            border-radius: 4px;
        }}
    """

    SCROLL_AREA = f"""
        QScrollArea {{
            border: none;
            background-color: {BG_MAIN};
        }}
        QScrollBar:vertical {{
            background: {BG_SECONDARY};
            width: 10px;
            border-radius: 5px;
        }}
        QScrollBar::handle:vertical {{
            background: {BORDER};
            border-radius: 5px;
            min-height: 20px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {ACCENT_START};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
    """

# ==================== 角色管理对话框 ====================

class RoleManagerDialog(QDialog):
    role_saved = pyqtSignal(dict)  # 发送保存的角色数据
    role_deleted = pyqtSignal(int, bool) # 发送删除的角色ID

    def __init__(self, novel_id: int, roles: list = None, parent=None):
        """
        :param roles: List of dict or SQLModel objects representing roles
        """
        super().__init__(parent)
        self.novel_id = novel_id
        self.roles = roles or []
        self.current_role_id = None
        self.is_trick_mode = False # 当前是否处于龙套模式（自动检测或手动切换）

        self.setStyleSheet(f"QDialog {{ background-color: {DarkStyles.BG_MAIN}; }}")
        self.setWindowTitle("角色管理")
        self.setModal(True)
        self.resize(900, 700)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.WindowCloseButtonHint)

        self.init_ui()
        self.refresh_list()

    def init_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 左侧列表区域
        left_panel = QWidget()
        left_panel.setFixedWidth(280)
        left_panel.setStyleSheet(f"background-color: {DarkStyles.BG_SECONDARY}; border-right: 1px solid {DarkStyles.BORDER};")
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(15, 15, 15, 15)
        left_layout.setSpacing(10)

        # 顶部操作栏
        header_layout = QHBoxLayout()
        self.type_combo = QComboBox()
        self.type_combo.addItems(["核心角色", "龙套角色"])
        self.type_combo.setStyleSheet(DarkStyles.COMBO_BOX)
        self.type_combo.currentTextChanged.connect(self.switch_role_type)

        add_btn = QPushButton("+ 新建")
        add_btn.setStyleSheet(DarkStyles.BUTTON_PRIMARY)
        add_btn.setFixedHeight(32)
        add_btn.clicked.connect(self.create_new_role)

        header_layout.addWidget(self.type_combo)
        header_layout.addWidget(add_btn)
        left_layout.addLayout(header_layout)

        # 列表
        self.role_list = QListWidget()
        self.role_list.setStyleSheet(DarkStyles.LIST_WIDGET)
        self.role_list.itemClicked.connect(self.on_item_selected)
        left_layout.addWidget(self.role_list)

        # 右侧详情区域
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(30, 25, 30, 25)
        right_layout.setSpacing(15)
        right_panel.setStyleSheet(f"background-color: {DarkStyles.BG_MAIN};")

        # 滚动区
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet(DarkStyles.SCROLL_AREA)

        form_widget = QWidget()
        self.form_layout = QFormLayout(form_widget)
        self.form_layout.setContentsMargins(0, 0, 0, 0)
        self.form_layout.setVerticalSpacing(15)
        self.form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        self.form_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)

        # 动态生成的控件引用
        self.inputs = {}

        scroll.setWidget(form_widget)
        right_layout.addWidget(scroll)

        # 底部按钮
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        del_btn = QPushButton("删除角色")
        del_btn.setStyleSheet(DarkStyles.BUTTON_DANGER)
        del_btn.setFixedHeight(36)
        del_btn.clicked.connect(self.delete_current_role)

        save_btn = QPushButton("保存修改")
        save_btn.setStyleSheet(DarkStyles.BUTTON_PRIMARY)
        save_btn.setFixedHeight(36)
        save_btn.clicked.connect(self.save_current_role)

        btn_layout.addWidget(del_btn)
        btn_layout.addWidget(save_btn)
        right_layout.addLayout(btn_layout)

        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_panel)

        self.build_form("core")

    def switch_role_type(self, text):
        self.is_trick_mode = (text == "龙套角色")
        mode = "trick" if self.is_trick_mode else "core"
        self.build_form(mode)
        self.refresh_list()
        self.clear_form()

    def build_form(self, mode: str):
        # 清除旧控件
        while self.form_layout.count():
            item = self.form_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self.inputs.clear()

        # 定义通用样式
        label_style = f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold; font-size: 13px;"

        # 辅助函数：创建带标签的输入框行 (用于单行独占的长文本)
        def create_row(label_text, widget, tooltip=None):
            row_widget = QWidget()
            row_layout = QHBoxLayout(row_widget)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.setSpacing(10)

            lbl = QLabel(f"{label_text}:")
            lbl.setStyleSheet(label_style)
            lbl.setFixedWidth(80)  # 固定标签宽度，对齐美观
            lbl.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

            widget.setStyleSheet(DarkStyles.TEXT_EDIT if isinstance(widget, QTextEdit) else DarkStyles.LINE_EDIT)
            if isinstance(widget, QTextEdit):
                widget.setMaximumHeight(100)
                widget.setMinimumHeight(60)

            row_layout.addWidget(lbl)
            row_layout.addWidget(widget, 1)  # 拉伸因子为1，填满剩余空间

            self.form_layout.addRow(row_widget)  # 将整个行作为一个字段加入主表单
            return widget

        # 辅助函数：创建紧凑的一行多列 (用于短字段)
        def create_compact_row(fields_config):
            """
            fields_config: list of tuples (key, label_text, widget_instance)
            """
            row_widget = QWidget()
            row_layout = QHBoxLayout(row_widget)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.setSpacing(15)

            for key, label_text, widget in fields_config:
                container = QWidget()
                col_layout = QVBoxLayout(container)
                col_layout.setContentsMargins(0, 0, 0, 0)
                col_layout.setSpacing(4)

                lbl = QLabel(f"{label_text}:")
                lbl.setStyleSheet(label_style)
                col_layout.addWidget(lbl)

                widget.setStyleSheet(DarkStyles.COMBO_BOX if isinstance(widget, QComboBox) else DarkStyles.LINE_EDIT)
                col_layout.addWidget(widget)

                row_layout.addWidget(container, 1)  # 平均分配空间
                self.inputs[key] = widget

            self.form_layout.addRow(row_widget)

        # ================= 核心角色字段构建 =================
        if mode == "core":
            # --- 第一行：短字段组合 (姓名, 年龄, 性别, 角色类型) ---
            # 姓名
            name_inp = QLineEdit()
            # 年龄
            age_inp = QLineEdit()
            # 性别
            gender_box = QComboBox()
            gender_box.addItems(["男", "女", "未知", "其他"])
            # 角色类型
            type_inp = QLineEdit()

            create_compact_row([
                ("name", "姓名", name_inp),
                ("age", "年龄", age_inp),
                ("gender", "性别", gender_box),
                ("role_type", "类型", type_inp)
            ])

            # --- 第二行：中长字段 (长相, 性格) ---
            # 长相
            looks_inp = QTextEdit()
            create_row("长相描述", looks_inp)
            self.inputs["looks"] = looks_inp

            # 性格
            char_inp = QTextEdit()
            create_row("性格特征", char_inp)
            self.inputs["character"] = char_inp

            # --- 第三行：长文本字段 (背景, 价值观) ---
            # 背景 (补全缺失字段)
            bg_inp = QTextEdit()
            create_row("角色背景", bg_inp)
            self.inputs["background"] = bg_inp

            # 价值观 (补全/优化)
            val_inp = QTextEdit()
            create_row("价值观", val_inp)
            self.inputs["values"] = val_inp

            # --- 第四行：状态与其他 ---
            # 最新状态
            status_inp = QLineEdit()
            create_row("最新状态", status_inp)
            self.inputs["latestStatus"] = status_inp

            # 其他信息
            other_inp = QTextEdit()
            create_row("其他信息", other_inp)
            self.inputs["other"] = other_inp

        # ================= 龙套角色字段构建 (保持原有逻辑或微调) =================
        else:
            # 龙套模式
            # 第一行：短字段
            name_inp = QLineEdit()
            func_inp = QLineEdit()  # 角色功能
            chapter_inp = QLineEdit()  # 出现章节

            create_compact_row([
                ("name", "姓名", name_inp),
                ("role_function", "功能/作用", func_inp),
                ("chapters_appear", "出现章节", chapter_inp)
            ])

            # 第二行：长相
            looks_inp = QTextEdit()
            create_row("长相描述", looks_inp)
            self.inputs["looks"] = looks_inp

            # 第三行：其他
            other_inp = QTextEdit()
            create_row("其他信息", other_inp)
            self.inputs["other"] = other_inp

        # 注意：create_compact_row 内部已经处理了 inputs 的赋值，
        # 但为了保险起见，确保所有控件都在 self.inputs 中
        # (上面的 create_compact_row 已经做了 self.inputs[key] = widget)

    def refresh_list(self):
        self.role_list.clear()
        filtered = [r for r in self.roles if self.is_trick_mode == getattr(r, 'is_trick', False) or (self.is_trick_mode and hasattr(r, 'role_function'))]

        # 简单模拟过滤，实际应根据传入数据结构调整
        # 假设传入的 roles 是字典列表，包含 'type' 字段区分，或者通过字段存在性判断
        # 这里为了演示，假设如果字典里有 'role_function' 且没有 'character' 则视为龙套，反之核心
        # 实际使用中建议数据源自带 type 标记

        display_list = []
        for r in self.roles:
            is_trick = hasattr(r, 'role_function') and not hasattr(r, 'character') if not isinstance(r, dict) else ('role_function' in r and 'character' not in r)
            # 修正逻辑：根据用户提供的类，龙套类有 role_function，核心类有 character
            # 如果传入的是 ORM 对象
            if not isinstance(r, dict):
                is_trick = hasattr(r, 'role_function') and getattr(r, 'character', None) is None
            else:
                is_trick = 'role_function' in r and 'character' not in r

            if is_trick == self.is_trick_mode:
                display_list.append(r)

        for r in display_list:
            name = r.name if hasattr(r, 'name') else r.get('name', '无名氏')
            r_id = r.id if hasattr(r, 'id') else r.get('id')

            item = QListWidgetItem(f"👤 {name}")
            item.setData(Qt.ItemDataRole.UserRole, r_id)
            # 存储完整数据以便编辑
            item.setData(Qt.ItemDataRole.UserRole + 1, r)
            self.role_list.addItem(item)

    def on_item_selected(self, item):
        data = item.data(Qt.ItemDataRole.UserRole + 1)
        self.current_role_id = item.data(Qt.ItemDataRole.UserRole)
        self.load_data_to_form(data)

    def load_data_to_form(self, data):
        if not data: return

        # 兼容对象和字典
        get_val = lambda k: getattr(data, k, None) if not isinstance(data, dict) else data.get(k)

        for key, widget in self.inputs.items():
            val = get_val(key)
            if val is not None:
                if isinstance(widget, QTextEdit):
                    widget.setPlainText(str(val))
                elif isinstance(widget, QComboBox):
                    idx = widget.findText(str(val))
                    if idx >= 0: widget.setCurrentIndex(idx)
                else:
                    widget.setText(str(val))

    def clear_form(self):
        for widget in self.inputs.values():
            if isinstance(widget, QTextEdit):
                widget.clear()
            elif isinstance(widget, QComboBox):
                widget.setCurrentIndex(0)
            else:
                widget.clear()
        self.current_role_id = None

    def create_new_role(self):
        self.clear_form()
        self.current_role_id = None
        # 聚焦到第一个输入框
        if self.inputs:
            next(iter(self.inputs.values())).setFocus()

    def get_form_data(self):
        data = {}
        for key, widget in self.inputs.items():
            if isinstance(widget, QTextEdit):
                data[key] = widget.toPlainText()
            elif isinstance(widget, QComboBox):
                data[key] = widget.currentText()
            else:
                data[key] = widget.text()

        data['novel_id'] = self.novel_id
        if self.is_trick_mode:
            data['_type'] = 'trick'
        else:
            data['_type'] = 'core'
        return data

    def save_current_role(self):
        data = self.get_form_data()
        if not data.get('name'):
            QMessageBox.warning(self, "提示", "角色姓名不能为空")
            return
        data['id'] = self.current_role_id # 如果是None则为新增
        self.role_saved.emit(data)

    def success_delete(self, flag: bool):
        """
        处理数据库删除操作后的回调
        :param flag: True 表示删除成功，False 表示失败
        """
        if flag:
            # 1. 成功提示
            QMessageBox.information(self, "删除成功", "角色已从数据库中移除。")

            # 2. 从本地数据源移除 (防止刷新时再次加载)
            if self.current_role_id is not None:
                # 过滤掉已删除的 ID
                self.roles = [
                    r for r in self.roles
                    if (getattr(r, 'id', None) != self.current_role_id) and
                       (isinstance(r, dict) and r.get('id') != self.current_role_id)
                ]

            # 3. 刷新左侧列表 (重新渲染)
            self.refresh_list()

            # 4. 清空右侧表单，避免残留数据
            self.clear_form()

            # 5. 更新状态栏 (如果有) 或重置按钮状态
            self.status_lbl.setText("已删除") if hasattr(self, 'status_lbl') else None

        else:
            # 删除失败处理
            QMessageBox.critical(
                self,
                "删除失败",
                "无法删除该角色，请稍后重试或检查网络连接。\n(数据库操作返回 False)"
            )
            # 失败时不刷新列表，保留当前选中状态，方便用户再次尝试

    def success_save(self, data: dict):
        """
        保存成功回调：强制注入类型字段，防止分类错误
        """

        QMessageBox.information(self, "成功", f"保存成功！")
        self.accept()

    def delete_current_role(self):
        if self.current_role_id is None:
            QMessageBox.warning(self, "提示", "请先选择一个角色")
            return

        rep = QMessageBox.question(self, "确认", "确定要删除该角色吗？",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if rep == QMessageBox.StandardButton.Yes:
            self.role_deleted.emit(self.current_role_id, self.is_trick_mode)
            self.clear_form()
            self.refresh_list()


class PromptTemplateManagerDialog(QDialog):
    # 信号定义
    template_saved = pyqtSignal(dict)  # 发送保存的模板数据 (包含 id, name, content, order_num)
    template_deleted = pyqtSignal(int)  # 发送删除的模板 ID

    def __init__(self, templates: list = None, parent=None):
        """
        :param templates: List of PromptTemplate objects or dicts
        """
        super().__init__(parent)
        self.templates = templates or []
        self.current_template_id = None

        self.setStyleSheet(f"QDialog {{ background-color: {DarkStyles.BG_MAIN}; }}")
        self.setWindowTitle("提示词模板管理")
        self.setModal(True)
        self.resize(900, 700)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.WindowCloseButtonHint)

        self.init_ui()
        self.refresh_list()

    def init_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- 左侧列表区域 ---
        left_panel = QWidget()
        left_panel.setFixedWidth(280)
        left_panel.setStyleSheet(
            f"background-color: {DarkStyles.BG_SECONDARY}; border-right: 1px solid {DarkStyles.BORDER};")
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(15, 15, 15, 15)
        left_layout.setSpacing(10)

        # 顶部标题/操作
        header_lbl = QLabel("模板列表")
        header_lbl.setStyleSheet(
            f"color: {DarkStyles.TEXT_MAIN}; font-size: 16px; font-weight: bold; margin-bottom: 10px;")

        add_btn = QPushButton("+ 新建模板")
        add_btn.setStyleSheet(DarkStyles.BUTTON_PRIMARY)
        add_btn.setFixedHeight(36)
        add_btn.clicked.connect(self.create_new_template)

        left_layout.addWidget(header_lbl)
        left_layout.addWidget(add_btn)

        # 列表控件
        self.template_list = QListWidget()
        self.template_list.setStyleSheet(DarkStyles.LIST_WIDGET)
        self.template_list.itemClicked.connect(self.on_item_selected)
        left_layout.addWidget(self.template_list)

        # --- 右侧详情区域 ---
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(30, 25, 30, 25)
        right_layout.setSpacing(15)
        right_panel.setStyleSheet(f"background-color: {DarkStyles.BG_MAIN};")

        # 滚动区 (防止内容过多)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet(DarkStyles.SCROLL_AREA)

        form_widget = QWidget()
        self.form_layout = QFormLayout(form_widget)
        self.form_layout.setContentsMargins(0, 0, 0, 0)
        self.form_layout.setVerticalSpacing(15)
        self.form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        self.form_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)

        # 动态生成的控件引用
        self.inputs = {}
        self._build_form()

        scroll.setWidget(form_widget)
        right_layout.addWidget(scroll)

        # 底部按钮栏
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        del_btn = QPushButton("删除模板")
        del_btn.setStyleSheet(DarkStyles.BUTTON_DANGER)
        del_btn.setFixedHeight(36)
        del_btn.clicked.connect(self.delete_current_template)

        save_btn = QPushButton("保存修改")
        save_btn.setStyleSheet(DarkStyles.BUTTON_PRIMARY)
        save_btn.setFixedHeight(36)
        save_btn.clicked.connect(self.save_current_template)

        btn_layout.addWidget(del_btn)
        btn_layout.addWidget(save_btn)
        right_layout.addLayout(btn_layout)

        # 组装主布局
        main_layout.addWidget(left_panel)
        main_layout.addWidget(right_panel)

    def _build_form(self):
        """构建右侧表单"""
        # 1. 模板名称
        lbl_name = QLabel("模板名称:")
        lbl_name.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold;")
        self.inputs['name'] = QLineEdit()
        self.inputs['name'].setPlaceholderText("例如：章节大纲生成器")
        self.inputs['name'].setStyleSheet(DarkStyles.LINE_EDIT)
        self.form_layout.addRow(lbl_name, self.inputs['name'])

        # 2. 排序编号
        lbl_order = QLabel("排序编号:")
        lbl_order.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold;")
        self.inputs['order_num'] = QSpinBox()
        self.inputs['order_num'].setRange(0, 9999)
        self.inputs['order_num'].setValue(0)
        self.inputs['order_num'].setStyleSheet(DarkStyles.SPIN_BOX)
        self.form_layout.addRow(lbl_order, self.inputs['order_num'])

        # 3. 模板内容 (主要区域)
        lbl_content = QLabel("模板内容:")
        lbl_content.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold;")
        self.inputs['content'] = QTextEdit()
        self.inputs['content'].setPlaceholderText("在此输入提示词模板，使用 {{variable}} 表示变量...")
        self.inputs['content'].setMinimumHeight(300)  # 保证有足够空间编辑
        self.inputs['content'].setStyleSheet(DarkStyles.TEXT_EDIT)
        self.form_layout.addRow(lbl_content, self.inputs['content'])

    def refresh_list(self):
        """刷新左侧列表"""
        self.template_list.clear()

        # 按 order_num 排序显示
        sorted_templates = sorted(self.templates,
                                  key=lambda x: getattr(x, 'order_num', 0) if not isinstance(x, dict) else x.get(
                                      'order_num', 0))

        for t in sorted_templates:
            # 兼容对象和字典
            name = t.name if hasattr(t, 'name') else t.get('name', '未命名模板')
            t_id = t.id if hasattr(t, 'id') else t.get('id')

            # 如果名字为空，显示默认文本
            if not name:
                name = f"未命名模板 (ID: {t_id})"

            item = QListWidgetItem(f"📄 {name}")
            item.setData(Qt.ItemDataRole.UserRole, t_id)
            # 存储完整数据以便编辑
            item.setData(Qt.ItemDataRole.UserRole + 1, t)
            self.template_list.addItem(item)

    def on_item_selected(self, item):
        """列表项点击事件"""
        data = item.data(Qt.ItemDataRole.UserRole + 1)
        self.current_template_id = item.data(Qt.ItemDataRole.UserRole)
        self.load_data_to_form(data)

    def load_data_to_form(self, data):
        """将数据加载到表单控件"""
        if not data:
            return

        # 辅助获取值函数
        get_val = lambda k: getattr(data, k, None) if not isinstance(data, dict) else data.get(k)

        # 加载名称
        self.inputs['name'].setText(str(get_val('name') or ""))

        # 加载排序号
        order_val = get_val('order_num')
        if order_val is not None:
            self.inputs['order_num'].setValue(int(order_val))
        else:
            self.inputs['order_num'].setValue(0)

        # 加载内容
        self.inputs['content'].setPlainText(str(get_val('content') or ""))

    def clear_form(self):
        """清空表单"""
        self.inputs['name'].clear()
        self.inputs['order_num'].setValue(0)
        self.inputs['content'].clear()
        self.current_template_id = None
        # 聚焦到名称输入框
        self.inputs['name'].setFocus()

    def create_new_template(self):
        """新建操作"""
        self.clear_form()
        # 可选：自动设置一个默认的排序号（当前最大+1）
        if self.templates:
            max_order = max(
                getattr(t, 'order_num', 0) if not isinstance(t, dict) else t.get('order_num', 0)
                for t in self.templates
            )
            self.inputs['order_num'].setValue(max_order + 1)

    def get_form_data(self) -> dict:
        """从表单获取数据"""
        return {
            'id': self.current_template_id,
            'name': self.inputs['name'].text().strip(),
            'order_num': self.inputs['order_num'].value(),
            'content': self.inputs['content'].toPlainText()
        }

    def save_current_template(self):
        """保存操作"""
        data = self.get_form_data()

        if not data['name']:
            QMessageBox.warning(self, "提示", "模板名称不能为空")
            self.inputs['name'].setFocus()
            return

        if not data['content']:
            rep = QMessageBox.question(self, "确认", "模板内容为空，确定要保存吗？",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if rep != QMessageBox.StandardButton.Yes:
                return
        self.template_saved.emit(data)

    def delete_current_template(self):
        """删除操作"""
        if self.current_template_id is None:
            QMessageBox.warning(self, "提示", "请先选择一个模板")
            return

        # 获取当前选中的名字用于提示
        current_item = self.template_list.currentItem()
        item_name = current_item.text() if current_item else "该模板"

        rep = QMessageBox.question(self, "确认删除", f"确定要删除模板 \"{item_name}\" 吗？\n此操作不可恢复。",
                                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if rep == QMessageBox.StandardButton.Yes:
            self.template_deleted.emit(self.current_template_id)
            # 立即在UI上清除，等待外部回调确认（或者像RoleManager那样在success_delete回调里再彻底清理）
            # 这里为了体验流畅，先清空表单，列表刷新通常由外部数据更新后触发，或者手动调用 refresh_list
            self.clear_form()
            # 如果外部是同步删除并更新了 self.templates，这里可以立即刷新
            # 但通常信号是异步或需要外部回调，所以这里暂时只清空选中状态
            self.template_list.setCurrentItem(None)

    # ================= 外部回调辅助方法 (可选) =================
    # 如果你的主窗口在接收到 signal 并完成 DB 操作后，想通知对话框更新 UI，可以调用这些方法

    def on_save_success(self, new_data: dict):
        """
        外部调用：当数据库保存成功后，更新本地列表并关闭或刷新
        :param new_data: 包含最新 ID 和数据的字典
        """
        # 1. 更新本地数据源
        new_data = dict(new_data)
        found = False
        for i, t in enumerate(self.templates):
            t_id = t.id if hasattr(t, 'id') else t.get('id')
            if t_id == new_data['id']:
                # 更新现有对象
                if hasattr(t, 'name'):
                    t.name = new_data['name']
                    t.content = new_data['content']
                    t.order_num = new_data['order_num']
                else:
                    t.update(new_data)
                found = True
                break

        if not found:
            # 如果是新增，添加到列表 (这里简单模拟创建一个字典，实际最好用 SQLModel 实例)
            self.templates.append(new_data)

        # 2. 刷新列表
        self.refresh_list()

        # 3. 提示并关闭 (或者保持打开让用户继续编辑)
        QMessageBox.information(self, "成功", "模板保存成功！")
        # self.accept()

    def on_delete_success(self):
        """
        外部调用：当数据库删除成功后，更新本地列表
        """
        if self.current_template_id is not None:
            self.templates = [
                t for t in self.templates
                if (getattr(t, 'id', None) != self.current_template_id) and
                   (isinstance(t, dict) and t.get('id') != self.current_template_id)
            ]
        self.refresh_list()
        self.clear_form()
        QMessageBox.information(self, "成功", "模板已删除")


class GenerationConfigDialog(QDialog):
    """
    AI 生成上下文配置对话框（角色彻底分离版）
    """
    config_confirmed = pyqtSignal(dict, bool)

    def __init__(self, novel_obj, chapters_list, templates_list,
                 core_roles=None, trick_roles=None, parent=None):
        """
        :param core_roles: 核心角色列表 (Role 对象)
        :param trick_roles: 龙套角色列表 (RoleTrick 对象)
        """
        super().__init__(parent)
        self.novel = novel_obj
        self.chapters = chapters_list if chapters_list else []
        self.templates = templates_list if templates_list else []
        self.core_roles = core_roles if core_roles else []
        self.trick_roles = trick_roles if trick_roles else []

        # 两组角色选中状态完全分离
        self.selected_core_ids = set()   # 核心角色ID
        self.selected_trick_ids = set()  # 龙套角色ID
        self.core_group = None  # 保存核心角色组
        self.trick_group = None  # 保存龙套角色组

        # 章节选中状态 {chapter_id: 'text'/'profile'}
        self.chapter_selections = {}

        self.setStyleSheet(f"QDialog {{ background-color: {DarkStyles.BG_MAIN}; }}")
        self.setWindowTitle("AI 生成上下文配置")
        self.setModal(True)
        self.resize(1000, 700)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.WindowCloseButtonHint)

        self.init_ui()
        self.load_data()

    # ------------------------------------------------------------
    # 界面构建
    # ------------------------------------------------------------
    def init_ui(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 左侧主区域（可滚动）
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(10, 10, 10, 10)
        left_layout.setSpacing(8)
        left_widget.setStyleSheet(f"background-color: {DarkStyles.BG_MAIN};")

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.setSpacing(8)

        # 1. 基础信息（模板 + 背景）
        scroll_layout.addWidget(self._create_basic_group())

        # 2. 核心角色组
        scroll_layout.addWidget(self._create_core_role_group())

        # 3. 龙套角色组
        scroll_layout.addWidget(self._create_trick_role_group())

        # 4. 章节上下文组（拉伸因子 2）
        chapter_group = self._create_chapter_group()
        chapter_group.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        scroll_layout.addWidget(chapter_group, 2)

        scroll_layout.addStretch(0)
        scroll_area.setWidget(scroll_content)
        left_layout.addWidget(scroll_area)

        # 底部确认按钮
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        cancel_btn = QPushButton("取消")
        cancel_btn.setStyleSheet(DarkStyles.BUTTON_SECONDARY)
        cancel_btn.setFixedHeight(32)
        cancel_btn.clicked.connect(self.reject)

        preview_btn = QPushButton("预览生成")
        preview_btn.setStyleSheet(DarkStyles.BUTTON_PRIMARY)
        preview_btn.setFixedHeight(32)
        preview_btn.clicked.connect(lambda :self.confirm_config(is_preview=True))

        confirm_btn = QPushButton("直接生成")
        confirm_btn.setStyleSheet(DarkStyles.BUTTON_PRIMARY)
        confirm_btn.setFixedHeight(32)
        confirm_btn.clicked.connect(self.confirm_config)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(preview_btn)
        btn_layout.addWidget(confirm_btn)
        left_layout.addLayout(btn_layout)

        # 右侧预览区域
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(10, 10, 10, 10)
        right_widget.setStyleSheet(f"background-color: {DarkStyles.BG_SECONDARY}; border-left: 1px solid {DarkStyles.BORDER};")

        title_lbl = QLabel("👁️ 实时预览")
        title_lbl.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-size: 14px; font-weight: bold;")
        right_layout.addWidget(title_lbl)

        self.preview_text = QTextEdit()
        self.preview_text.setReadOnly(True)
        self.preview_text.setStyleSheet(f"""
            QTextEdit {{
                background-color: {DarkStyles.BG_INPUT};
                color: {DarkStyles.TEXT_MAIN};
                border: 1px solid {DarkStyles.BORDER};
                border-radius: 4px;
                padding: 6px;
                font-family: "Consolas", monospace;
                font-size: 11px;
            }}
        """)
        self.preview_text.setPlaceholderText("选中项将在此显示...")
        right_layout.addWidget(self.preview_text)

        main_layout.addWidget(left_widget, 3)
        main_layout.addWidget(right_widget, 1)

    def _create_basic_group(self):
        """基础信息组：模板 + 背景复选框（一行）"""
        group = QGroupBox()
        group.setStyleSheet(DarkStyles.GROUP_BOX.replace("margin-top: 12px;", "margin-top: 6px;"))
        layout = QHBoxLayout(group)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(12)

        layout.addWidget(QLabel("📝 写手模板:"))
        self.template_combo = QComboBox()
        self.template_combo.setStyleSheet(DarkStyles.COMBO_BOX)
        self.template_combo.setMinimumWidth(180)
        self.template_combo.currentTextChanged.connect(self.update_preview)
        layout.addWidget(self.template_combo)

        layout.addSpacing(10)
        self.cb_other = QCheckBox("其他设定")
        self.cb_power = QCheckBox("力量体系")
        self.cb_world = QCheckBox("世界观")
        self.cb_info = QCheckBox("小说简介")
        style = f"""
            QCheckBox {{ color: {DarkStyles.TEXT_MAIN}; font-size: 12px; spacing: 4px; }}
            QCheckBox::indicator {{ width: 16px; height: 16px; border-radius: 3px; border: 1px solid {DarkStyles.BORDER}; background: {DarkStyles.BG_INPUT}; }}
            QCheckBox::indicator:checked {{ background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {DarkStyles.ACCENT_START}, stop:1 {DarkStyles.ACCENT_END}); }}
        """
        for cb in (self.cb_other, self.cb_power, self.cb_world, self.cb_info):
            cb.setStyleSheet(style)
            cb.stateChanged.connect(self.update_preview)
            layout.addWidget(cb)

        layout.addStretch()
        return group

    def _create_core_role_group(self):
        """核心角色组"""
        group = self._create_role_group_internal("⭐ 核心角色", is_core=True)
        self.core_group = group  # 保存引用
        return group
    def _create_trick_role_group(self):
        """龙套角色组"""
        group = self._create_role_group_internal("👥 龙套角色", is_core=False)
        self.trick_group = group  # 保存引用
        return group

    def _create_role_group_internal(self, title, is_core):
        """角色组通用构建"""
        group = QGroupBox()
        group.setStyleSheet(DarkStyles.GROUP_BOX.replace("margin-top: 12px;", "margin-top: 6px;"))
        layout = QVBoxLayout(group)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        # 标题行 + 操作按钮
        header = QWidget()
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        lbl = QLabel(title)
        lbl.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold; font-size: 13px;")
        header_layout.addWidget(lbl)
        header_layout.addStretch()

        btn_all = QPushButton("全选")
        btn_all.setStyleSheet(f"QPushButton {{ background: {DarkStyles.BG_INPUT}; color: {DarkStyles.TEXT_MAIN}; border: 1px solid {DarkStyles.BORDER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")
        btn_clear = QPushButton("清空")
        btn_clear.setStyleSheet(f"QPushButton {{ background: transparent; color: {DarkStyles.DANGER}; border: 1px solid {DarkStyles.DANGER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")

        if is_core:
            btn_all.clicked.connect(lambda: self._batch_select_core(True))
            btn_clear.clicked.connect(lambda: self._batch_select_core(False))
        else:
            btn_all.clicked.connect(lambda: self._batch_select_trick(True))
            btn_clear.clicked.connect(lambda: self._batch_select_trick(False))

        header_layout.addWidget(btn_all)
        header_layout.addWidget(btn_clear)
        layout.addWidget(header)

        # 网格卡片（直接放入，无内部滚动，由外部滚动区处理溢出）
        grid = QGridLayout()
        grid.setContentsMargins(4, 4, 4, 4)
        grid.setSpacing(6)

        roles = self.core_roles if is_core else self.trick_roles
        row, col = 0, 0
        max_cols = 3
        for role in roles:
            card = self._create_role_card(role, is_core)
            grid.addWidget(card, row, col)
            col += 1
            if col >= max_cols:
                col = 0
                row += 1

        layout.addLayout(grid)
        return group

    def _create_role_card(self, role, is_core):
        """创建单个角色卡片，存储组别和ID"""
        r_id = getattr(role, 'id', 0)
        r_name = getattr(role, 'name', 'Unknown')
        # 根据组别获取选中状态
        selected = (r_id in self.selected_core_ids) if is_core else (r_id in self.selected_trick_ids)

        card = QWidget()
        card.setCursor(Qt.CursorShape.PointingHandCursor)
        self._update_card_style(card, selected)

        # 存储属性，便于批量更新
        card.setProperty("role_id", r_id)
        card.setProperty("is_core", is_core)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(2)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        avatar = QLabel("👤")
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setStyleSheet(f"font-size: 18px; background: {DarkStyles.BG_MAIN}; border-radius: 12px; min-width: 24px; min-height: 24px;")
        layout.addWidget(avatar)

        lbl_name = QLabel(r_name)
        lbl_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_name.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold; font-size: 11px;")
        lbl_name.setWordWrap(True)
        layout.addWidget(lbl_name)

        extra = ""
        if hasattr(role, 'role_type'):
            extra = getattr(role, 'role_type', '')
        elif hasattr(role, 'role_function'):
            extra = getattr(role, 'role_function', '')
        if extra:
            lbl_extra = QLabel(extra[:8] + "..." if len(extra) > 8 else extra)
            lbl_extra.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lbl_extra.setStyleSheet(f"color: {DarkStyles.TEXT_MUTED}; font-size: 9px;")
            layout.addWidget(lbl_extra)

        def toggle(event=None):
            if is_core:
                if r_id in self.selected_core_ids:
                    self.selected_core_ids.discard(r_id)
                else:
                    self.selected_core_ids.add(r_id)
            else:
                if r_id in self.selected_trick_ids:
                    self.selected_trick_ids.discard(r_id)
                else:
                    self.selected_trick_ids.add(r_id)
            self._update_card_style(card, (r_id in self.selected_core_ids) if is_core else (r_id in self.selected_trick_ids))
            self.update_preview()

        card.mousePressEvent = toggle
        # 子控件不拦截鼠标事件
        for child in card.findChildren(QWidget):
            child.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        return card

    def _update_card_style(self, card, selected):
        if selected:
            card.setStyleSheet(f"background: {DarkStyles.ACCENT_START}20; border: 2px solid {DarkStyles.ACCENT_START}; border-radius: 6px;")
        else:
            card.setStyleSheet(f"background: {DarkStyles.BG_INPUT}; border: 1px solid {DarkStyles.BORDER}; border-radius: 6px;")

    # ---------- 批量操作核心角色 ----------
    def _batch_select_core(self, select_all):
        if select_all:
            for role in self.core_roles:
                self.selected_core_ids.add(getattr(role, 'id', 0))
        else:
            self.selected_core_ids.clear()
        self._refresh_role_group_cards(self.core_group, is_core=True)
        self.update_preview()

    def _batch_select_trick(self, select_all):
        if select_all:
            for role in self.trick_roles:
                self.selected_trick_ids.add(getattr(role, 'id', 0))
        else:
            self.selected_trick_ids.clear()
        self._refresh_role_group_cards(self.trick_group, is_core=False)
        self.update_preview()

    def _refresh_role_group_cards(self, group, is_core):
        """刷新指定组内所有卡片的选中样式"""
        if not group:
            return
        grid = group.findChild(QGridLayout)
        if not grid:
            return
        for i in range(grid.count()):
            item = grid.itemAt(i)
            if item and item.widget():
                card = item.widget()
                role_id = card.property("role_id")
                if role_id is not None:
                    selected = (role_id in self.selected_core_ids) if is_core else (role_id in self.selected_trick_ids)
                    self._update_card_style(card, selected)

    # ---------- 章节相关 ----------
    def _create_chapter_group(self):
        group = QGroupBox()
        group.setStyleSheet(DarkStyles.GROUP_BOX.replace("margin-top: 12px;", "margin-top: 6px;"))
        layout = QVBoxLayout(group)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        # 标题行 + 操作按钮
        header = QWidget()
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        lbl = QLabel("📖 章节上下文")
        lbl.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold; font-size: 13px;")
        header_layout.addWidget(lbl)
        header_layout.addStretch()

        # MODIFIED: 新增“正文+10”和“简介+10”按钮
        btn_plus10_text = QPushButton("正文+10")
        btn_plus10_text.setStyleSheet(f"QPushButton {{ background: {DarkStyles.BG_INPUT}; color: {DarkStyles.TEXT_MAIN}; border: 1px solid {DarkStyles.BORDER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")
        btn_plus10_text.clicked.connect(self._batch_select_chapters_plus10_text)

        btn_plus10_profile = QPushButton("简介+10")
        btn_plus10_profile.setStyleSheet(f"QPushButton {{ background: {DarkStyles.BG_INPUT}; color: {DarkStyles.TEXT_MAIN}; border: 1px solid {DarkStyles.BORDER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")
        btn_plus10_profile.clicked.connect(self._batch_select_chapters_plus10_profile)

        btn_all_text = QPushButton("全选正文")
        btn_all_text.setStyleSheet(f"QPushButton {{ background: {DarkStyles.BG_INPUT}; color: {DarkStyles.TEXT_MAIN}; border: 1px solid {DarkStyles.BORDER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")
        btn_all_profile = QPushButton("全选简介")
        btn_all_profile.setStyleSheet(f"QPushButton {{ background: {DarkStyles.BG_INPUT}; color: {DarkStyles.TEXT_MAIN}; border: 1px solid {DarkStyles.BORDER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")
        btn_clear = QPushButton("清空")
        btn_clear.setStyleSheet(f"QPushButton {{ background: transparent; color: {DarkStyles.DANGER}; border: 1px solid {DarkStyles.DANGER}; border-radius: 3px; font-size: 11px; padding: 2px 8px; }}")

        btn_all_text.clicked.connect(lambda: self._batch_select_chapters('text'))
        btn_all_profile.clicked.connect(lambda: self._batch_select_chapters('profile'))
        btn_clear.clicked.connect(self._batch_clear_chapters)

        # MODIFIED: 调整按钮顺序
        header_layout.addWidget(btn_plus10_text)
        header_layout.addWidget(btn_plus10_profile)
        header_layout.addWidget(btn_all_text)
        header_layout.addWidget(btn_all_profile)
        header_layout.addWidget(btn_clear)
        layout.addWidget(header)

        # 章节列表滚动区
        self.chapter_scroll = QScrollArea()
        self.chapter_scroll.setWidgetResizable(True)
        self.chapter_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.chapter_scroll.setStyleSheet(DarkStyles.SCROLL_AREA)
        self.chapter_scroll.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.chapter_container = QWidget()
        self.chapter_list_layout = QVBoxLayout(self.chapter_container)
        self.chapter_list_layout.setContentsMargins(4, 4, 4, 4)
        self.chapter_list_layout.setSpacing(4)

        self.chapter_scroll.setWidget(self.chapter_container)
        layout.addWidget(self.chapter_scroll)
        return group

    def _build_chapter_list(self):
        """重建章节列表（按 chapter_number 降序）"""
        for i in reversed(range(self.chapter_list_layout.count())):
            widget = self.chapter_list_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()

        if not self.chapters:
            self.chapter_list_layout.addWidget(QLabel("暂无章节"))
            return

        # MODIFIED: 按 chapter_number 降序排序
        sorted_chapters = sorted(
            self.chapters,
            key=lambda c: getattr(c, 'chapter_number', 0),
            reverse=True
        )
        for chap in sorted_chapters:
            row = self._create_chapter_row(chap)
            self.chapter_list_layout.addWidget(row)

    def _create_chapter_row(self, chap):
        row = QWidget()
        row.setStyleSheet(f"background: {DarkStyles.BG_INPUT}; border-radius: 4px; padding: 4px;")
        layout = QHBoxLayout(row)
        layout.setContentsMargins(8, 4, 8, 4)
        layout.setSpacing(10)

        c_id = getattr(chap, 'id', 0)
        c_title = getattr(chap, 'title', 'No Title')
        # MODIFIED: 显示章节号
        chap_num = getattr(chap, 'chapter_number', None)
        if chap_num is not None:
            display_title = f"{chap_num}. {c_title}"
        else:
            display_title = c_title

        has_text = bool(getattr(chap, 'text', None))
        has_profile = bool(getattr(chap, 'profile', None))

        lbl = QLabel(display_title)
        lbl.setStyleSheet(f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold; font-size: 12px;")
        lbl.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        layout.addWidget(lbl)

        cb_style = f"""
            QCheckBox {{
                color: {DarkStyles.TEXT_MAIN};
                font-size: 12px;
                spacing: 6px;
            }}
            QCheckBox::indicator {{
                width: 20px;
                height: 20px;
                border-radius: 4px;
                border: 1px solid {DarkStyles.BORDER};
                background: {DarkStyles.BG_MAIN};
            }}
            QCheckBox::indicator:checked {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {DarkStyles.ACCENT_START}, stop:1 {DarkStyles.ACCENT_END});
            }}
        """
        cb_text = QCheckBox("正文")
        cb_text.setStyleSheet(cb_style)
        cb_text.setEnabled(has_text)
        cb_profile = QCheckBox("简介")
        cb_profile.setStyleSheet(cb_style)
        cb_profile.setEnabled(has_profile)

        current = self.chapter_selections.get(c_id)
        if current == 'text' and has_text:
            cb_text.setChecked(True)
        elif current == 'profile' and has_profile:
            cb_profile.setChecked(True)

        def on_text_clicked(checked):
            if cb_text.isChecked():
                if cb_profile.isChecked():
                    cb_profile.blockSignals(True)
                    cb_profile.setChecked(False)
                    cb_profile.blockSignals(False)
                self.chapter_selections[c_id] = 'text'
            else:
                if not cb_profile.isChecked():
                    self.chapter_selections.pop(c_id, None)
            self.update_preview()

        def on_profile_clicked(checked):
            if cb_profile.isChecked():
                if cb_text.isChecked():
                    cb_text.blockSignals(True)
                    cb_text.setChecked(False)
                    cb_text.blockSignals(False)
                self.chapter_selections[c_id] = 'profile'
            else:
                if not cb_text.isChecked():
                    self.chapter_selections.pop(c_id, None)
            self.update_preview()

        cb_text.clicked.connect(on_text_clicked)
        cb_profile.clicked.connect(on_profile_clicked)

        layout.addWidget(cb_text)
        layout.addWidget(cb_profile)
        return row

    # ---------- 批量章节 ----------
    def _batch_select_chapters(self, mode):
        for chap in self.chapters:
            cid = getattr(chap, 'id', 0)
            if mode == 'text' and getattr(chap, 'text', None):
                self.chapter_selections[cid] = 'text'
            elif mode == 'profile' and getattr(chap, 'profile', None):
                self.chapter_selections[cid] = 'profile'
        self._build_chapter_list()
        self.update_preview()

    def _batch_clear_chapters(self):
        self.chapter_selections.clear()
        self._build_chapter_list()
        self.update_preview()

    # MODIFIED: 新增两个快速选择方法
    def _batch_select_chapters_plus10_text(self):
        self._batch_select_chapters_plus10('text')

    def _batch_select_chapters_plus10_profile(self):
        self._batch_select_chapters_plus10('profile')

    def _batch_select_chapters_plus10(self, mode):
        """按 chapter_number 降序，每次增加选择10章（或剩余未选中的）"""
        # 所有章节按编号降序排序
        sorted_chaps = sorted(
            self.chapters,
            key=lambda c: getattr(c, 'chapter_number', 0),
            reverse=True
        )

        added = 0
        for chap in sorted_chaps:
            cid = getattr(chap, 'id', 0)
            # 跳过已选中的章节
            if cid in self.chapter_selections:
                continue

            # 检查是否有对应内容
            has_content = False
            if mode == 'text':
                has_content = bool(getattr(chap, 'text', None))
            elif mode == 'profile':
                has_content = bool(getattr(chap, 'profile', None))

            if has_content:
                self.chapter_selections[cid] = mode
                added += 1
                if added >= 10:
                    break

        # 刷新界面
        self._build_chapter_list()
        self.update_preview()

    # ---------- 数据加载 ----------
    def load_data(self):
        # 模板
        self.template_combo.clear()
        if not self.templates:
            self.template_combo.addItem("无可用模板", None)
        else:
            for t in sorted(self.templates, key=lambda x: getattr(x, 'order_num', 0) or 0):
                self.template_combo.addItem(getattr(t, 'name', 'Unknown'), getattr(t, 'id', 0))

        # 背景复选框
        has_other = bool(getattr(self.novel, 'other_settings', None))
        has_power = bool(getattr(self.novel, 'power_system', None))
        has_world = bool(getattr(self.novel, 'world', None))
        has_info = bool(getattr(self.novel, 'info', None))
        self.cb_other.setChecked(has_other)
        self.cb_other.setEnabled(has_other)
        self.cb_other.setText("其他设定" if has_other else "其他设定 (无)")
        self.cb_power.setChecked(has_power)
        self.cb_power.setEnabled(has_power)
        self.cb_power.setText("力量体系" if has_power else "力量体系 (无)")
        self.cb_world.setChecked(has_world)
        self.cb_world.setEnabled(has_world)
        self.cb_world.setText("世界观" if has_world else "世界观 (无)")
        self.cb_info.setChecked(has_info)
        self.cb_info.setEnabled(has_info)
        self.cb_info.setText("小说简介" if has_info else "小说简介 (无)")

        # 章节列表
        self._build_chapter_list()

        self.update_preview()

    # ---------- 预览 ----------
    def update_preview(self):
        lines = [f"模板：{self.template_combo.currentText()}", "-" * 20]

        bg = []
        if self.cb_other.isChecked():
            bg.append("其他")
        if self.cb_power.isChecked():
            bg.append("力量")
        if self.cb_world.isChecked():
            bg.append("世界")
        if self.cb_info.isChecked():
            bg.append("简介")
        lines.append(f"背景：{', '.join(bg) or '无'}")

        lines.append(f"章节：{len(self.chapter_selections)}个")
        for i, (cid, dtype) in enumerate(self.chapter_selections.items()):
            if i >= 4:
                lines.append("  ...")
                break
            title = next((getattr(c, 'title', '?') for c in self.chapters if getattr(c, 'id', 0) == cid), '?')
            lines.append(f"  - {title} ({'正文' if dtype == 'text' else '简介'})")

        core_count = len(self.selected_core_ids)
        trick_count = len(self.selected_trick_ids)
        lines.append(f"角色：核心 {core_count} 个，龙套 {trick_count} 个")

        # 列出部分核心角色
        if core_count > 0:
            names = []
            for rid in list(self.selected_core_ids)[:3]:
                role = next((r for r in self.core_roles if getattr(r, 'id', 0) == rid), None)
                if role:
                    names.append(getattr(role, 'name', '?'))
            if names:
                lines.append(f"  核心: {', '.join(names)}{'...' if core_count > 3 else ''}")

        # 列出部分龙套角色
        if trick_count > 0:
            names = []
            for rid in list(self.selected_trick_ids)[:3]:
                role = next((r for r in self.trick_roles if getattr(r, 'id', 0) == rid), None)
                if role:
                    names.append(getattr(role, 'name', '?'))
            if names:
                lines.append(f"  龙套: {', '.join(names)}{'...' if trick_count > 3 else ''}")

        self.preview_text.setText("\n".join(lines))

    # ---------- 确认 ----------
    def confirm_config(self, is_preview=False):
        if not any([self.cb_other.isChecked(), self.cb_power.isChecked(), self.cb_world.isChecked(), self.cb_info.isChecked()]) \
                and not self.chapter_selections \
                and not self.selected_core_ids and not self.selected_trick_ids:
            QMessageBox.warning(self, "提示", "请至少选择一项背景、章节或角色！")
            return
        config = {
            "template_id": self.template_combo.currentData(),
            "novel_context": {
                "other_settings": self.cb_other.isChecked(),
                "power_system": self.cb_power.isChecked(),
                "world_view": self.cb_world.isChecked(),
                "synopsis": self.cb_info.isChecked()
            },
            "chapters": dict(self.chapter_selections),
            "core_roles": list(self.selected_core_ids),
            "trick_roles": list(self.selected_trick_ids)
        }
        self.config_confirmed.emit(config, is_preview)
        if is_preview:
            pass
        else:
            self.accept()

    def show_preview(self, res):
        """
        显示 AI 生成文本的预览对话框
        :param res: 要显示的文本内容
        """
        preview_dialog = QDialog(self)
        preview_dialog.setWindowTitle("生成预览")
        preview_dialog.resize(800, 600)
        layout = QVBoxLayout(preview_dialog)

        text_edit = QTextEdit()
        text_edit.setPlainText(res)
        text_edit.setReadOnly(True)
        layout.addWidget(text_edit)

        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(preview_dialog.accept)
        layout.addWidget(close_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        preview_dialog.exec()


class ChapterSelectionDialog(QDialog):
    """自定义章节选择弹窗"""

    def __init__(self, chapters, selected_ids=None, parent=None):
        # 确保这里调用的是 QDialog 的构造函数
        super().__init__(parent)
        self.setWindowTitle("选择携带章节")
        self.setMinimumSize(400, 500)
        self.selected_ids = selected_ids or []

        layout = QVBoxLayout(self)

        lbl = QLabel("请勾选需要作为上下文参考的章节（支持多选）：")
        layout.addWidget(lbl)

        self.list_widget = QListWidget()
        self.list_widget.setSelectionMode(QAbstractItemView.SelectionMode.MultiSelection)
        layout.addWidget(self.list_widget)

        for ch in chapters:
            item_text = f"第{ch.chapter_number}章 {ch.title}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.ItemDataRole.UserRole, ch.id)
            if ch.id in self.selected_ids:
                item.setSelected(True)
            self.list_widget.addItem(item)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        cancel_btn = QPushButton("取消")
        cancel_btn.clicked.connect(self.reject)
        confirm_btn = QPushButton("确认")
        confirm_btn.clicked.connect(self.accept)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(confirm_btn)
        layout.addLayout(btn_layout)

    def get_selected_ids(self):
        ids = []
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if item.isSelected():
                ids.append(item.data(Qt.ItemDataRole.UserRole))
        return ids


from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QWidget, QFormLayout, QTextEdit, QLineEdit, QMessageBox,
    QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal


# 假设 DarkStyles 类已从您的主文件导入
# from your_style_file import DarkStyles

class NovelInfoDialog(QDialog):
    """
    小说信息修改对话框 (修复版)
    修复点：强制设置表单容器背景色，消除白色背景块
    """
    info_saved = pyqtSignal(dict)

    def __init__(self, novel_data: dict = None, parent=None):
        super().__init__(parent)
        self.novel_data = novel_data or {}

        # 1. 设置对话框整体背景
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {DarkStyles.BG_MAIN};
                color: {DarkStyles.TEXT_MAIN};
            }}
        """)

        self.setWindowTitle("修改小说信息")
        self.setModal(True)
        self.resize(850, 750)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.WindowCloseButtonHint)

        self.init_ui()
        self.load_data()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 25, 30, 25)
        main_layout.setSpacing(20)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        # 确保滚动区域本身也是透明的或深色背景
        scroll.setStyleSheet(f"""
            QScrollArea {{
                background-color: {DarkStyles.BG_MAIN};
                border: none;
            }}
            QScrollBar:vertical {{
                background: {DarkStyles.BG_SECONDARY};
                width: 10px;
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical {{
                background: {DarkStyles.TEXT_MUTED};
                border-radius: 5px;
                min-height: 20px;
            }}
        """)

        # 【关键修复】创建表单容器 widget
        form_widget = QWidget()

        # 【关键修复】强制设置 form_widget 的背景色为深色，覆盖默认白色
        form_widget.setStyleSheet(f"""
            QWidget {{
                background-color: {DarkStyles.BG_MAIN};
                color: {DarkStyles.TEXT_MAIN};
            }}
        """)

        self.form_layout = QFormLayout(form_widget)
        self.form_layout.setContentsMargins(0, 0, 0, 0)
        self.form_layout.setVerticalSpacing(20)
        self.form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        self.form_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)

        self.inputs = {}

        # --- 通用样式 (字体 14px) ---
        # 确保标签颜色明亮
        label_style = f"color: {DarkStyles.TEXT_MAIN}; font-weight: bold; font-size: 14px; padding-right: 10px;"

        # 输入框通用样式 (替换原有的 13px 为 14px)
        input_style_base = "font-size: 14px; padding: 8px; border-radius: 6px;"

        # 1. 标题
        lbl_title = QLabel("小说标题:")
        lbl_title.setStyleSheet(label_style)
        self.inputs['title'] = QLineEdit()
        self.inputs['title'].setPlaceholderText("请输入小说标题")
        # 合并 DarkStyles 的基础样式和我们的字体/背景修正
        self.inputs['title'].setStyleSheet(f"""
            QLineEdit {{
                background-color: {DarkStyles.BG_INPUT};
                color: {DarkStyles.TEXT_MAIN};
                border: 1px solid {DarkStyles.BORDER_COLOR};
                {input_style_base}
            }}
            QLineEdit:focus {{
                border: 1px solid {DarkStyles.PRIMARY_COLOR};
            }}
        """)
        self.inputs['title'].setFixedHeight(42)
        self.form_layout.addRow(lbl_title, self.inputs['title'])

        # 2. 简介
        lbl_info = QLabel("小说简介:")
        lbl_info.setStyleSheet(label_style)
        self.inputs['info'] = QTextEdit()
        self.inputs['info'].setPlaceholderText("请输入小说的故事梗概...")
        self.inputs['info'].setMinimumHeight(140)
        self.inputs['info'].setStyleSheet(f"""
            QTextEdit {{
                background-color: {DarkStyles.BG_INPUT};
                color: {DarkStyles.TEXT_MAIN};
                border: 1px solid {DarkStyles.BORDER_COLOR};
                {input_style_base}
            }}
            QTextEdit:focus {{
                border: 1px solid {DarkStyles.PRIMARY_COLOR};
            }}
        """)
        self.form_layout.addRow(lbl_info, self.inputs['info'])

        # 3. 世界观
        lbl_world = QLabel("世界观设定:")
        lbl_world.setStyleSheet(label_style)
        self.inputs['world'] = QTextEdit()
        self.inputs['world'].setPlaceholderText("描述背景世界、地理、历史...")
        self.inputs['world'].setMinimumHeight(140)
        self.inputs['world'].setStyleSheet(self.inputs['info'].styleSheet())  # 复用样式
        self.form_layout.addRow(lbl_world, self.inputs['world'])

        # 4. 力量体系
        lbl_power = QLabel("力量体系:")
        lbl_power.setStyleSheet(label_style)
        self.inputs['power_system'] = QTextEdit()
        self.inputs['power_system'].setPlaceholderText("描述修炼等级、魔法体系...")
        self.inputs['power_system'].setMinimumHeight(140)
        self.inputs['power_system'].setStyleSheet(self.inputs['info'].styleSheet())
        self.form_layout.addRow(lbl_power, self.inputs['power_system'])

        # 5. 其他设定 (新增)
        lbl_other = QLabel("其他设定:")
        lbl_other.setStyleSheet(label_style)
        self.inputs['other_settings'] = QTextEdit()
        self.inputs['other_settings'].setPlaceholderText("补充说明、备注...")
        self.inputs['other_settings'].setMinimumHeight(140)
        self.inputs['other_settings'].setStyleSheet(self.inputs['info'].styleSheet())
        self.form_layout.addRow(lbl_other, self.inputs['other_settings'])

        scroll.setWidget(form_widget)
        main_layout.addWidget(scroll)

        # --- 底部按钮 ---
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.setSpacing(15)

        cancel_btn = QPushButton("取消")
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {DarkStyles.BG_SECONDARY};
                color: {DarkStyles.TEXT_MAIN};
                border: 1px solid {DarkStyles.BORDER_COLOR};
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {DarkStyles.HOVER_COLOR};
            }}
        """)
        cancel_btn.setFixedHeight(44)
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton("保存修改")
        save_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {DarkStyles.PRIMARY_COLOR};
                color: #ffffff;
                border: none;
                border-radius: 6px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {DarkStyles.PRIMARY_HOVER};
            }}
        """)
        save_btn.setFixedHeight(44)
        save_btn.clicked.connect(self.save_info)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(save_btn)
        main_layout.addLayout(btn_layout)

    def load_data(self):
        if not self.novel_data:
            return
        get_val = lambda k: getattr(self.novel_data, k, None) if not isinstance(self.novel_data,
                                                                                dict) else self.novel_data.get(k)

        title_val = get_val('title')
        if title_val:
            self.inputs['title'].setText(str(title_val))

        for field in ['info', 'world', 'power_system', 'other_settings']:
            val = get_val(field)
            if val:
                self.inputs[field].setPlainText(str(val))

    def get_form_data(self) -> dict:
        return {
            'title': self.inputs['title'].text().strip(),
            'info': self.inputs['info'].toPlainText().strip(),
            'world': self.inputs['world'].toPlainText().strip(),
            'power_system': self.inputs['power_system'].toPlainText().strip(),
            'other_settings': self.inputs['other_settings'].toPlainText().strip()
        }

    def save_info(self):
        data = self.get_form_data()
        if not data['title']:
            QMessageBox.warning(self, "提示", "小说标题不能为空！")
            self.inputs['title'].setFocus()
            return
        self.info_saved.emit(data)
        # 如需自动关闭，请在外部信号处理成功后调用 self.accept()
