from PySide6.QtCore import Qt, QEvent, QObject, Signal, QTimer, QThread, QSettings
from PySide6.QtGui import QColor, QTextBlockFormat, QTextCursor, QFont, QTextCharFormat
from PySide6.QtWidgets import (
    QFrame, QVBoxLayout, QLabel, QInputDialog,
    QPushButton, QGridLayout, QWidget, QMessageBox,
    QListWidgetItem, QListWidget, QAbstractItemView, QApplication, QCheckBox, QDialog, QTextEdit, QSlider, QHBoxLayout
)
import re

from model  import *

from modules.ui_dialog import RoleManagerDialog, PromptTemplateManagerDialog, GenerationConfigDialog, \
    ChapterSelectionDialog, NovelInfoDialog
from uitl import MySQLDB



class ServiceRun(QObject):
    # 样式常量
    STYLE_NORMAL = "background-color: #3c3f4a; border-radius: 8px; border: 1px solid #555a6b;"
    STYLE_SELECTED = "background-color: #4f5569; border-radius: 8px; border: 2px solid #bd93f9;"
    STYLE_DELETE_BTN = (
        "QPushButton { background-color: rgba(255, 100, 100, 200); border-radius: 12px; "
        "color: white; font-weight: bold; font-size: 16px; border: none; } "
        "QPushButton:hover { background-color: rgba(255, 50, 50, 200); } "
        "QPushButton:pressed { background-color: rgba(200, 0, 0, 200); }"
    )
    # 模板常量
    PROMPTS_TEMPLATE_TEXT = "正文编写"
    PROMPTS_TEMPLATE_PROFILE = "简介提取"
    PROMPTS_TEMPLATE_CORE_ROLE = "核心角色提取"
    PROMPTS_TEMPLATE_TRICK_ROLE = "龙套角色提取"
    PROMPTS_TEMPLATE_ROLE_STATUS = "角色状态更新"

    def __init__(self, parent_window, /):
        super().__init__()
        self.parent_window = parent_window
        self.ui = parent_window.ui

        # 状态变量
        self.current_selected_card = None
        self.current_book = None
        self._current_editing_chapter = None
        self.view_mode = 'text'  # 'text' or 'profile'
        self._is_updating_item = False  # 防止信号递归

        # ---------- 附加信息管理 ----------
        self._current_editing_additional = None  # 当前正在编辑的附加信息对象
        self._is_updating_additional_item = False  # 防止附加信息列表信号递归
        self.additional_save_timer = QTimer()  # 附加信息专用保存定时器
        self.additional_save_timer.setSingleShot(True)
        self.additional_save_timer.timeout.connect(self._auto_save_additional_content)
        # --------------------------------

        self.is_ai_chat_visible = False  # AI 显示
        self.ai_selected_chapter_ids = []  # 选中的章节 ID 列表
        self.ai_selected_core_role_ids = []  # 选中的核心角色 ID 列表
        self.ai_selected_trick_role_ids = []  # 选中的龙套角色 ID 列表

        # ---------- AI 展示模式新增属性 ----------
        self.ai_mode_active = False  # 是否处于 AI 展示模式
        self.ai_display_mode = False  # 当前是否显示 AI 内容（用于切换）
        self.ai_generated_content = ""  # 存储最近一次非简介模板生成的 AI 内容
        self.original_content_for_ai = ""  # 进入 AI 模式前保存的原始内容
        self._is_ai_writing = False  # 标记当前是否由 AI 写入（避免触发保存）
        # ----------------------------------------

        # 数据库
        self.db = MySQLDB(db_name="new_hope_test", reset_on_init=False, echo=False)

        # 定时器
        self.save_timer = QTimer()
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self._auto_save_current_content)

        self._init_book_list()
        self._bind_events()

        # ---------- 新增：字体/边距设置 ----------
        self.settings = QSettings("MyNovelApp", "ServiceRun")  # 永久存储

        # 获取 UI 控件引用（已在 ui 中定义）
        self.font_combo = self.ui.combo_font_family
        self.spacing_slider = self.ui.slider_line_spacing
        self.font_size_slider = self.ui.slider_font_size
        self.margin_slider = self.ui.slider_margins
        self.line_spacing_label = self.ui.label_line_value
        self.font_size_label = self.ui.label_size_value
        self.margin_label = self.ui.label_margin_value

        # 为三个滑动条安装事件过滤器以优化滚轮手感
        self.spacing_slider.installEventFilter(self)
        self.font_size_slider.installEventFilter(self)
        self.margin_slider.installEventFilter(self)

        # 初始化编辑器样式（移除所有字体设置）
        self._init_editor_style()

        # 连接信号
        self.font_combo.currentIndexChanged.connect(self._on_font_family_changed)
        self.spacing_slider.valueChanged.connect(self._on_line_spacing_changed)
        self.font_size_slider.valueChanged.connect(self._on_font_size_changed)
        self.margin_slider.valueChanged.connect(self._on_margin_changed)

        # 加载保存的设置并应用到编辑器
        self._load_and_apply_settings()

        # 加载附加信息列表
        self._load_additional_list()

        # 字数统计
        self.num_count_init()

        # 安装事件过滤器到编辑器，用于拦截粘贴事件
        self.ui.plainTextEdit_novel_content.installEventFilter(self)



    # ================== 初始化与事件绑定 ==================


    def num_count_init(self):
        self.word_count_label = QLabel("字数: 0")
        self.word_count_label.setStyleSheet("""
                QLabel {
                    color: #bd93f9;
                    font-size: 12px;
                    font-weight: bold;
                    padding: 4px 12px;
                    background-color: #44475a;
                    border-radius: 4px;
                    border: 1px solid #6272a4;
                }
            """)
        self.word_count_label.setAlignment(Qt.AlignRight)

        # 将字数统计标签添加到右下角
        if hasattr(self.ui, 'plainTextEdit_novel_content'):
            parent_widget = self.ui.plainTextEdit_novel_content.parent()
            if parent_widget:
                layout = parent_widget.layout()
                if layout and isinstance(layout, QVBoxLayout):
                    h_layout = QHBoxLayout()
                    h_layout.addStretch()
                    h_layout.addWidget(self.word_count_label)
                    layout.addLayout(h_layout)
                    # 设置标签右边距
                    h_layout.setContentsMargins(0, 0, 10, 5)

        self.ui.plainTextEdit_novel_content.textChanged.connect(self._update_word_count)
        self._update_word_count()


    def _init_book_list(self):
        layout = self.ui.scrollAreaWidgetContents_2.layout()
        layout.setSpacing(10)
        layout.setContentsMargins(10, 10, 10, 10)

        for novel in self.db.list(NovelsTest):
            layout.addWidget(self._create_book_card(novel.id, novel.title))

        self._load_ai_templates()  # 加载模板

    def _bind_events(self):
        # 滚动区域事件过滤
        self.scroll_area = self.ui.scrollArea_2
        self.scroll_area.viewport().installEventFilter(self)

        # 按钮连接
        btn_map = {
            self.ui.pushButton_2: self.add_novel,
            self.ui.pushButton_4: self.open_selected_book,
            self.ui.btn_novel_close: self.close_curr_book,
            self.ui.add_chapter: self.add_chapter,
            self.ui.delete_chapter: self.delete_chapter,
            self.ui.btn_novel_outline: self.toggle_view_mode,
            self.ui.btn_roles: self.role_management,
            self.ui.btn_promp: self.promp_management,
            self.ui.btn_chapter: self.chapter_generated,
            self.ui.btn_ai: self.toggle_ai_chat,
            self.ui.btn_use_temp: self._use_selected_template,
            self.ui.btn_preview_temp: self._preview_selected_template,
            self.ui.btn_select_chapters: self._open_chapter_selector,
            self.ui.btn_ai_clear: self._clear_selected_chapters,
            self.ui.btn_ai_save: self._on_ai_manual_save,
            self.ui.btn_stop: self.stop_ai_generation,
            self.ui.btn_novel_config: self._set_novel_config,
            # 附加信息界面按钮绑定
            self.ui.add_additional: self.add_additional_info,
            self.ui.delete_additional: self.delete_additional_info,
        }
        for btn, func in btn_map.items():
            btn.clicked.connect(func)

        # 附加信息列表事件
        if hasattr(self.ui, 'list_additional'):
            additional_list = self.ui.list_additional
            additional_list.setDragDropMode(QAbstractItemView.InternalMove)
            additional_list.setDefaultDropAction(Qt.MoveAction)
            additional_list.itemClicked.connect(self._on_additional_item_clicked)
            additional_list.installEventFilter(self)  # 用于拦截 F2 和 FocusOut
            additional_list.itemChanged.connect(self._on_additional_item_changed)
            additional_list.model().rowsMoved.connect(self._on_additional_reordered)

        # 附加信息文本框内容变化监听 (用于自动保存)
        if hasattr(self.ui, 'add_info_text'):
            self.ui.add_info_text.textChanged.connect(self._on_additional_text_changed)

        # ---------- AI 展示按钮 ----------
        self.ui.btn_stop.setEnabled(False)  # 初始状态禁用
        self.ui.btn_ai_show.setEnabled(False)
        self.ui.btn_ai_show.clicked.connect(self._toggle_ai_display)
        # --------------------------------

        # 章节列表配置
        chapter_list = self.ui.listWidget_chapters
        chapter_list.setDragDropMode(QAbstractItemView.InternalMove)
        chapter_list.setDefaultDropAction(Qt.MoveAction)
        chapter_list.itemClicked.connect(self._on_chapter_clicked)
        chapter_list.model().rowsMoved.connect(self._on_chapters_reordered)
        chapter_list.installEventFilter(self)  # 用于拦截 F2 和 FocusOut
        chapter_list.itemChanged.connect(self._on_chapter_item_changed)

    def eventFilter(self, obj, event):
        """
        事件过滤器
        """
        try:
            # ========== 新增：Ctrl+S 保存快捷键 ==========
            if obj == self.ui.plainTextEdit_novel_content and event.type() == QEvent.Type.KeyPress:
                # 检测 Ctrl+S 保存快捷键
                if event.key() == Qt.Key_S and event.modifiers() == Qt.ControlModifier:
                    self._force_save_current_content()
                    # 可选：显示保存成功的视觉反馈
                    self._show_save_feedback()
                    return True  # 拦截事件，防止继续传播
            # 拦截编辑器的粘贴事件，清理多余换行
            if obj == self.ui.plainTextEdit_novel_content and event.type() == QEvent.Type.KeyPress:
                # 检测 Ctrl+V 粘贴快捷键
                if event.key() == Qt.Key_V and event.modifiers() == Qt.ControlModifier:
                    self._handle_smart_paste()
                    return True  # 拦截原粘贴事件

                # 检测 Shift+Insert 粘贴（另一种常见粘贴方式）
                if event.key() == Qt.Key_Insert and event.modifiers() == Qt.ShiftModifier:
                    self._handle_smart_paste()
                    return True

            # 优化滑动条的滚轮手感
            if event.type() == QEvent.Type.Wheel and isinstance(obj, QSlider):
                # 获取当前的步长设置，或者直接定义一个较大的步长
                # 默认 Qt Slider 滚轮一步通常是 1 或 pageStep/10，这里我们强制设为最大值的 2% 或固定值 5
                step = max(1, int(obj.maximum() * 0.02))
                if step < 2: step = 2  # 保证最小步长
                delta = event.angleDelta().y()
                if delta > 0:
                    obj.setValue(obj.value() + step)
                elif delta < 0:
                    obj.setValue(obj.value() - step)
                return True  # 拦截事件，防止默认行为（默认行为太慢）

            # 处理滚轮横向滚动
            if hasattr(self,
                       'scroll_area') and obj == self.scroll_area.viewport() and event.type() == QEvent.Type.Wheel:
                hbar = self.scroll_area.horizontalScrollBar()
                if hbar:
                    hbar.setValue(hbar.value() - event.angleDelta().y())
                return True  # 事件已处理

            # 处理章节列表的按键事件
            if obj == self.ui.listWidget_chapters and event.type() == QEvent.Type.KeyPress:
                if event.key() == Qt.Key_F2:
                    current_item = self.ui.listWidget_chapters.currentItem()
                    if current_item:
                        self._force_save_current_content()
                        self.ui.listWidget_chapters.editItem(current_item)
                        return True
                if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                    current_item = self.ui.listWidget_chapters.currentItem()
                    if current_item and self.ui.listWidget_chapters.isPersistentEditorOpen(current_item):
                        self.ui.listWidget_chapters.commitData.emit(
                            self.ui.listWidget_chapters.itemWidget(current_item))
                        self.ui.listWidget_chapters.closePersistentEditor(current_item)
                        return True

            if obj == self.ui.listWidget_chapters and event.type() == QEvent.Type.FocusOut:
                self._commit_pending_title_edit()

            # 处理附加信息列表的按键事件
            if obj == self.ui.list_additional and event.type() == QEvent.Type.KeyPress:
                if event.key() == Qt.Key_F2:
                    current_item = self.ui.list_additional.currentItem()
                    if current_item:
                        self._save_additional_text_force()
                        self.ui.list_additional.editItem(current_item)
                        return True
                if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                    current_item = self.ui.list_additional.currentItem()
                    if current_item and self.ui.list_additional.isPersistentEditorOpen(current_item):
                        self.ui.list_additional.commitData.emit(
                            self.ui.list_additional.itemWidget(current_item))
                        self.ui.list_additional.closePersistentEditor(current_item)
                        return True

            if obj == self.ui.list_additional and event.type() == QEvent.Type.FocusOut:
                self._commit_pending_additional_title_edit()

        except Exception:
            pass
        return super().eventFilter(obj, event) if hasattr(super(), 'eventFilter') else False

    def _show_save_feedback(self):
        """显示保存成功的短暂提示"""
        # 保存当前状态栏文本（如果有状态栏的话）
        # 或者使用临时标签显示提示

        # 方案1：改变字数统计标签的颜色作为反馈
        original_style = self.word_count_label.styleSheet()

        # 高亮样式（绿色闪烁）
        highlight_style = """
            QLabel {
                color: #50fa7b;
                font-size: 12px;
                font-weight: bold;
                padding: 4px 12px;
                background-color: #44475a;
                border-radius: 4px;
                border: 1px solid #50fa7b;
            }
        """

        self.word_count_label.setStyleSheet(highlight_style)
        self.word_count_label.setText("✓ 已保存")

        # 300ms 后恢复原样
        QTimer.singleShot(300, lambda: (
            self.word_count_label.setStyleSheet(original_style),
            self._update_word_count()  # 恢复字数显示
        ))

    # ================== 书籍管理逻辑 ==================
    def _set_novel_config(self):
        dlg = NovelInfoDialog(self.current_book)
        dlg.info_saved.connect(self.handle_novel_info_save)
        dlg.exec()

    def handle_novel_info_save(self, data: dict):
        self.db.update(self.current_book, data)

    def add_novel(self):
        title, ok = QInputDialog.getText(self.parent_window, "新增书籍", "请输入书名：")
        if ok and title.strip():
            title = title.strip()
            new_id = self.db.add(NovelsTest(title=title)).id
            self.ui.scrollAreaWidgetContents_2.layout().addWidget(self._create_book_card(new_id, title))

    def delete_book(self, card):
        if QMessageBox.question(
                self.parent_window, "确认删除", "确定要删除小说吗？此操作不可恢复！",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        ) != QMessageBox.StandardButton.Yes:
            return

        if self.current_selected_card == card:
            self.current_selected_card = None

        self.db.delete(NovelsTest, card.book_id)
        layout = self.ui.scrollAreaWidgetContents_2.layout()
        layout.removeWidget(card)
        card.deleteLater()

    def on_card_clicked(self, clicked_card):
        if self.current_selected_card == clicked_card:
            self.current_selected_card = None
            return
        if self.current_selected_card:
            self.current_selected_card.set_selected(False)
        self.current_selected_card = clicked_card

    def open_selected_book(self):
        if not self.current_selected_card:
            QMessageBox.information(self.parent_window, "提示", "请先选择一本小说！")
            return
        self._launch_book_interface(self.current_selected_card.book_id)

    def open_book_by_id(self, book_id):
        self._launch_book_interface(book_id)

    def close_curr_book(self):
        # 退出 AI 展示模式
        self._exit_ai_display_mode(preserve_content=False)
        self._force_save_current_content()
        self.current_book = None
        self._current_editing_chapter = None
        self.save_timer.stop()

        self.ui.plainTextEdit_novel_content.clear()
        self.ui.listWidget_chapters.clear()
        self.ui.stackedWidget.setCurrentWidget(self.ui.home)
        # 【新增】清空字数统计
        self._update_word_count()

    def _create_book_card(self, book_id, book_title="未命名"):
        card = ClickableFrame()
        card.setClickStyles(self.STYLE_NORMAL, self.STYLE_SELECTED)
        card.book_id = book_id
        card.clicked_signal.connect(self.on_card_clicked)
        card.double_clicked_signal.connect(lambda bid=book_id: self.open_book_by_id(bid))

        grid = QGridLayout(card)
        grid.setContentsMargins(5, 5, 5, 5)
        grid.setSpacing(0)

        delete_btn = QPushButton("×")
        delete_btn.setFixedSize(24, 24)
        delete_btn.setStyleSheet(self.STYLE_DELETE_BTN)
        delete_btn.clicked.connect(lambda checked: self.delete_book(card))
        grid.addWidget(delete_btn, 0, 1, Qt.AlignRight | Qt.AlignTop)

        content_widget = QWidget()
        content_widget.setAttribute(Qt.WA_TransparentForMouseEvents)
        v_layout = QVBoxLayout(content_widget)
        v_layout.setAlignment(Qt.AlignCenter)
        v_layout.setContentsMargins(0, 0, 0, 0)

        cover = QLabel("📘")
        cover.setAlignment(Qt.AlignCenter)
        cover.setStyleSheet("font-size: 48px;")

        title_lbl = QLabel(book_title)
        title_lbl.setAlignment(Qt.AlignCenter)
        title_lbl.setStyleSheet("color: #f8f8f2; font-weight: bold;")
        title_lbl.setWordWrap(True)

        v_layout.addWidget(cover)
        v_layout.addWidget(title_lbl)
        grid.addWidget(content_widget, 1, 0, 1, 2, Qt.AlignCenter)
        grid.setRowStretch(1, 1)
        return card

    # ================== 章节管理逻辑 ==================
    def _handle_smart_paste(self):
        """智能粘贴：清理多余换行符"""
        clipboard = QApplication.clipboard()
        text = clipboard.text()

        if not text:
            return

        # 清理多余换行：将连续的两个及以上换行替换为单个换行
        # 先标准化换行符
        text = text.replace('\r\n', '\n').replace('\r', '\n')

        # 将连续多个换行（2个及以上）替换为单个换行
        import re
        text = re.sub(r'\n{2,}', '\n', text)

        # 在光标位置插入清理后的文本
        cursor = self.ui.plainTextEdit_novel_content.textCursor()
        cursor.insertText(text)

        # 确保插入后格式正确
        self._ensure_document_format()

    def _ensure_document_format(self):
        """确保整个文档的格式一致，防止输入回车后格式丢失"""
        editor = self.ui.plainTextEdit_novel_content

        # 获取当前字体设置
        font_family = self.font_combo.currentText()
        font_size = self.font_size_slider.value()

        # 创建字符格式
        char_format = QTextCharFormat()
        char_format.setFont(QFont(font_family, font_size))

        # 设置文档的默认字符格式（关键：新输入的文本会使用这个格式）
        editor.setCurrentCharFormat(char_format)

        # 同时应用到整个文档
        cursor = editor.textCursor()
        cursor.beginEditBlock()
        cursor.select(QTextCursor.Document)
        cursor.mergeCharFormat(char_format)
        cursor.endEditBlock()
        cursor.clearSelection()
        editor.setTextCursor(cursor)



    def _launch_book_interface(self, book_id):
        if not book_id:
            return

        # 切换书籍前保存
        if self.current_book and self.current_book.id != book_id:
            self._force_save_current_content()

        self.current_book = self.db.get(NovelsTest, book_id)
        if not self.current_book:
            QMessageBox.warning(self.parent_window, "错误", "未找到该小说数据")
            return

        self._load_chapter_list()

        # 自动选中第一章
        chapter_list = self.ui.listWidget_chapters
        if chapter_list.count() > 0:
            chapter_list.setCurrentRow(0)
            self._on_chapter_clicked(chapter_list.item(0))
        else:
            self.ui.plainTextEdit_novel_content.clear()
            self._current_editing_chapter = None

        # 刷新 AI 配置面板
        self.refresh_ai_config_panel()

        self.ui.stackedWidget.setCurrentWidget(self.ui.novel_work)

    def _load_chapter_list(self):
        chapter_list = self.ui.listWidget_chapters
        chapter_list.clear()
        if not self.current_book:
            return

        # 获取所有章节
        chapters = [c for c in self.db.list(ChapterText) if c.novel_id == self.current_book.id]
        chapters.sort(key=lambda x: x.chapter_number)

        chapter_list.blockSignals(True)
        try:
            for chapter in chapters:
                item_title = f"第{chapter.chapter_number}章 {chapter.title}"
                item = QListWidgetItem(item_title)
                item.setData(Qt.UserRole, chapter.id)
                item.setFlags(item.flags() | Qt.ItemIsEditable)

                has_profile = bool(chapter.profile and chapter.profile.strip())
                if has_profile:
                    item.setForeground(Qt.GlobalColor.green)
                    item.setForeground(QColor("#66BB6A"))
                    # 可选：稍微加粗一点点，但不要太高亮
                    font = item.font()
                    font.setBold(False)  # 保持正常粗细通常更柔和，或者设为 True 看喜好
                    item.setFont(font)
                else:
                    item.setForeground(Qt.GlobalColor.white)
                    item.setForeground(QColor("#CCCCCC"))
                chapter_list.addItem(item)
        finally:
            chapter_list.blockSignals(False)

    def add_chapter(self):
        self._commit_pending_title_edit()
        self._force_save_current_content()

        if not self.current_book:
            return

        all_chapters = [c for c in self.db.list(ChapterText) if c.novel_id == self.current_book.id]
        next_num = max([c.chapter_number for c in all_chapters], default=0) + 1

        new_chapter = ChapterText(
            novel_id=self.current_book.id,
            chapter_number=next_num,
            title="新建章节",
            text="",
            profile=""
        )
        self.db.add(new_chapter)

        self._load_chapter_list()

        last_row = self.ui.listWidget_chapters.count() - 1
        if last_row >= 0:
            self.ui.listWidget_chapters.setCurrentRow(last_row)
            self.ui.listWidget_chapters.scrollToBottom()

            # 【关键修复】：先选中项目，然后强制应用格式，再进入编辑模式
            current_item = self.ui.listWidget_chapters.item(last_row)

            # 先加载章节内容（此时编辑器为空）
            self._on_chapter_clicked(current_item, refresh=False)

            # 【新增】强制应用当前所有格式设置到编辑器
            self._force_apply_all_formats()

            QApplication.processEvents()
            self.ui.listWidget_chapters.editItem(current_item)

    def _force_apply_all_formats(self):
        """强制应用所有格式设置到编辑器（用于新建章节时）"""
        editor = self.ui.plainTextEdit_novel_content

        # 1. 应用字体
        self._apply_font()

        # 2. 应用行间距
        current_spacing = self.spacing_slider.value()
        self._apply_line_spacing(current_spacing)

        # 3. 应用边距
        current_margin = self.margin_slider.value()
        editor.setViewportMargins(current_margin, 0, current_margin, 0)

        # 4. 【关键】设置文档的默认字符格式，防止输入时格式丢失
        font_family = self.font_combo.currentText()
        font_size = self.font_size_slider.value()

        char_format = QTextCharFormat()
        char_format.setFont(QFont(font_family, font_size))
        editor.setCurrentCharFormat(char_format)

        # 5. 强制刷新
        editor.viewport().update()
        editor.repaint()

    def delete_chapter(self):
        if not self._current_editing_chapter:
            QMessageBox.information(self.parent_window, "提示", "请先选择要删除的章节")
            return

        if QMessageBox.question(
                self.parent_window, "确认删除", "确定要删除章节吗？此操作不可恢复！",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        ) != QMessageBox.StandardButton.Yes:
            return

        deleted_id = self._current_editing_chapter.id
        current_row = self.ui.listWidget_chapters.currentRow()

        # 从数据库删除
        self.db.delete(ChapterText, deleted_id)

        # 重新排序并更新数据库
        self._renumber_chapters()

        # 清空状态
        self._current_editing_chapter = None
        self.ui.plainTextEdit_novel_content.clear()

        # 刷新列表并恢复选中
        self._load_chapter_list()
        new_count = self.ui.listWidget_chapters.count()

        if new_count > 0:
            new_row = min(current_row, new_count - 1)
            new_item = self.ui.listWidget_chapters.item(new_row)
            if new_item:
                self.ui.listWidget_chapters.setCurrentItem(new_item)
                self.ui.listWidget_chapters.scrollToItem(new_item, QAbstractItemView.PositionAtCenter)
                self._on_chapter_clicked(new_item)
        else:
            self.ui.listWidget_chapters.setCurrentRow(-1)

    def _renumber_chapters(self):
        """重新计算所有章节号并更新数据库"""
        if not self.current_book:
            return

        # 获取当前列表顺序
        chapter_list = self.ui.listWidget_chapters
        chapters_in_order = []

        for i in range(chapter_list.count()):
            item = chapter_list.item(i)
            chapter_id = item.data(Qt.UserRole)
            chapter = self.db.get(ChapterText, chapter_id)
            if chapter:
                chapters_in_order.append(chapter)

        # 按列表顺序重新编号
        updates = []
        for idx, chapter in enumerate(chapters_in_order, start=1):
            if chapter.chapter_number != idx:
                chapter.chapter_number = idx
                updates.append(chapter)

        if updates:
            for chapter in updates:
                self.db.update(chapter, {"chapter_number": chapter.chapter_number})

    def _update_current_chapter_color(self):
        """根据当前章节是否有简介，更新列表项颜色"""
        if not self._current_editing_chapter or not self.current_book:
            return

        chapter_list = self.ui.listWidget_chapters
        current_row = chapter_list.currentRow()
        if current_row < 0:
            return

        item = chapter_list.item(current_row)
        if not item:
            return

        # 重新从对象获取最新数据（因为刚保存过，内存对象应该是最新的）
        has_profile = bool(self._current_editing_chapter.profile and self._current_editing_chapter.profile.strip())

        if has_profile:
            item.setForeground(Qt.GlobalColor.green)
        else:
            item.setForeground(Qt.GlobalColor.white)

    def _on_chapters_reordered(self, parent, start, end, destination, row):
        """拖拽排序后触发重编号"""
        self._commit_pending_title_edit()
        self._force_save_current_content()

        # 获取当前所有章节项的顺序
        chapter_list = self.ui.listWidget_chapters
        items_data = []

        # 保存当前所有项的数据和状态
        for i in range(chapter_list.count()):
            item = chapter_list.item(i)
            chapter_id = item.data(Qt.UserRole)
            items_data.append({
                'id': chapter_id,
                'text': item.text(),
                'foreground': item.foreground()
            })

        # 重新编号数据库
        self._renumber_chapters()

        # 更新列表项的文字（章节号可能变了）
        chapter_list.blockSignals(True)
        try:
            for i, data in enumerate(items_data, start=1):
                chapter = self.db.get(ChapterText, data['id'])
                if chapter:
                    new_text = f"第{chapter.chapter_number}章 {chapter.title}"
                    item = chapter_list.item(i - 1)
                    item.setText(new_text)
                    # 恢复颜色
                    item.setForeground(data['foreground'])
        finally:
            chapter_list.blockSignals(False)

        # 确保当前选中的章节内容不变
        current_item = chapter_list.currentItem()
        if current_item:
            self._on_chapter_clicked(current_item, refresh=False)

    def _on_chapter_clicked(self, item, refresh=True):
        # 切换章节时退出 AI 展示模式
        self._exit_ai_display_mode(preserve_content=False)

        if refresh:
            self._force_save_current_content()

        chapter_id = item.data(Qt.UserRole)
        if not chapter_id:
            return

        chapter = self.db.get(ChapterText, chapter_id)
        if chapter:
            self._current_editing_chapter = chapter
            content = ""
            if self.view_mode == 'text':
                content = chapter.text or ""
            elif self.view_mode == 'profile':
                content = getattr(chapter, 'profile', "") or ""

            # 【修复】先设置文本，再应用格式，确保格式正确应用
            self.ui.plainTextEdit_novel_content.setPlainText(content)

            # 应用所有格式
            self._force_apply_all_formats()

            # 【新增】更新字数统计
            self._update_word_count()

            # 强制刷新编辑器
            self.ui.plainTextEdit_novel_content.repaint()
        else:
            self._current_editing_chapter = None
            self.ui.plainTextEdit_novel_content.clear()
            self._update_word_count()

    def _on_chapter_item_changed(self, item):
        if self._is_updating_item:
            return
        if not item or not item.data(Qt.UserRole):
            return
        self._save_chapter_title_from_item(item)

    def _commit_pending_title_edit(self):
        """
        【核心修复】：强制提交当前正在编辑的 List Item 数据。
        当用户点击其他地方（如正文编辑区）导致 FocusOut 时调用。
        """
        chapter_list = self.ui.listWidget_chapters
        current_item = chapter_list.currentItem()

        if current_item and chapter_list.isPersistentEditorOpen(current_item):
            # 强制提交编辑器数据到 Item
            chapter_list.commitData.emit(chapter_list.itemWidget(current_item))
            chapter_list.closePersistentEditor(current_item)
            QApplication.processEvents()
            # 立即保存到数据库
            self._save_chapter_title_from_item(current_item)

    def _save_chapter_title_from_item(self, item):
        chapter_id = item.data(Qt.UserRole)
        if not chapter_id:
            return

        chapter = self.db.get(ChapterText, chapter_id)
        if not chapter:
            return

        new_text = item.text().strip()
        # 解析格式：第 X 章 标题
        match = re.match(r'^(?:第(\d+)\s*章\s*)?(.*)$', new_text)
        title_part = match.group(2).strip() if match else new_text

        if not title_part:
            title_part = "未命名章节"

        if chapter.title != title_part:
            chapter.title = title_part
            self.db.update(chapter, {"title": title_part})
            # 修正显示格式，防止用户输入奇怪的格式
            expected = f"第{chapter.chapter_number}章 {title_part}"
            if item.text() != expected:
                self._is_updating_item = True
                item.setText(expected)
                self._is_updating_item = False

    def toggle_view_mode(self):
        """切换 正文/简介 模式"""
        self._force_save_current_content()
        old_mode = self.view_mode
        self.view_mode = 'profile' if self.view_mode == 'text' else 'text'

        if old_mode != self.view_mode:
            current_item = self.ui.listWidget_chapters.currentItem()
            if current_item:
                # 重新加载当前章节在新模式下的内容
                self._on_chapter_clicked(current_item, refresh=False)

        self._update_view_buttons_style()

    def _update_view_buttons_style(self):
        normal_style = "QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }"
        active_style = "QPushButton { background-color: #bd93f9; color: black; font-weight: bold; border: 2px solid white; }"

        # 假设 btn_novel_outline 是切换到 profile 模式的按钮，需根据实际 UI 调整逻辑
        # 这里简化处理，仅做示例
        if self.view_mode == 'profile':
            self.ui.btn_novel_outline.setStyleSheet(active_style)
            # 对应正文按钮设为 normal
            if hasattr(self.ui, 'btn_novel_view_text'):
                self.ui.btn_novel_view_text.setStyleSheet(normal_style)
        else:
            self.ui.btn_novel_outline.setStyleSheet(normal_style)
            if hasattr(self.ui, 'btn_novel_view_text'):
                self.ui.btn_novel_view_text.setStyleSheet(active_style)

    # ================== 自动保存机制 ==================
    def _on_content_changed(self):
        """当编辑器内容变化时调用"""
        if self._is_ai_writing:
            # AI 写入不触发保存
            return
        if self.ai_mode_active:
            # 用户手动编辑，退出 AI 模式但保留当前内容作为新原始内容
            self._exit_ai_display_mode(preserve_content=True)
            return
        if not self._current_editing_chapter:
            return

        if self.save_timer.isActive():
            self.save_timer.stop()
        self.save_timer.start(1000)  # 1 秒防抖

    def _auto_save_current_content(self):
        self._force_save_current_content()

    def _force_save_current_content(self):
        """立即保存当前正文/简介内容"""
        if self.ai_mode_active:
            # AI 模式下不保存
            return
        if not self._current_editing_chapter:
            return

        # 双重保险：先提交可能正在编辑的标题
        self._commit_pending_title_edit()

        current_text = self.ui.plainTextEdit_novel_content.toPlainText()

        if self.view_mode == 'text':
            target_field = 'text'
            current_value = getattr(self._current_editing_chapter, 'text', "")
        elif self.view_mode == 'profile':
            target_field = 'profile'
            current_value = getattr(self._current_editing_chapter, 'profile', "")
        else:
            return

        if current_text != current_value:
            setattr(self._current_editing_chapter, target_field, current_text)
            self.db.update(self._current_editing_chapter, {target_field: current_text})
            self._update_current_chapter_color()

    # ================== 附加信息管理逻辑  ==================

    def _update_word_count(self):
        """更新当前编辑器的字数统计（番茄规则：所有可见字符，不含换行）"""
        if not hasattr(self.ui, 'plainTextEdit_novel_content'):
            return

        text = self.ui.plainTextEdit_novel_content.toPlainText()

        # 所有可见字符都算1字（不含换行符）
        total = len(text) - text.count('\n')

        # 格式化显示
        if total >= 10000:
            display = f"字数: {total / 10000:.1f}万"
        else:
            display = f"字数: {total}"

        self.word_count_label.setText(display)


    def _load_additional_list(self):
        """加载附加信息列表到 UI"""
        if not hasattr(self.ui, 'list_additional'):
            return

        list_widget = self.ui.list_additional
        list_widget.clear()

        # 获取所有附加信息
        items = self.db.list(AdditionalInformation)
        # 可以根据需要排序，例如按 ID 倒序
        items.sort(key=lambda x: x.id, reverse=True)

        list_widget.blockSignals(True)
        try:
            for item in items:
                display_text = item.title if item.title else "无标题"
                q_item = QListWidgetItem(display_text)
                q_item.setData(Qt.UserRole, item.id)
                q_item.setFlags(q_item.flags() | Qt.ItemIsEditable)
                list_widget.addItem(q_item)
        finally:
            list_widget.blockSignals(False)

        # 如果有数据，默认选中第一个并加载内容
        if list_widget.count() > 0:
            list_widget.setCurrentRow(0)
            self._on_additional_item_clicked(list_widget.item(0))
        else:
            # 清空文本框和当前编辑对象
            if hasattr(self.ui, 'add_info_text'):
                self.ui.add_info_text.clear()
            self._current_editing_additional = None

    def _on_additional_item_clicked(self, item):
        """点击附加信息列表项，加载正文到文本框"""
        if not item:
            return
        # 保存当前正在编辑的内容
        self._save_additional_text_force()
        info_id = item.data(Qt.UserRole)
        if not info_id:
            return

        info_obj = self.db.get(AdditionalInformation, info_id)
        if info_obj:
            self._current_editing_additional = info_obj
            if hasattr(self.ui, 'add_info_text'):
                self.ui.add_info_text.setPlainText(info_obj.text or "")
                # self._apply_font()
                # current_spacing = self.spacing_slider.value()
                # self._apply_line_spacing(current_spacing)

        else:
            self._current_editing_additional = None
            if hasattr(self.ui, 'add_info_text'):
                self.ui.add_info_text.clear()

    def _on_additional_item_changed(self, item):
        """附加信息列表项文本改变时保存标题"""
        if self._is_updating_additional_item:
            return
        if not item or not item.data(Qt.UserRole):
            return
        self._save_additional_title_from_item(item)

    def _on_additional_reordered(self, parent, start, end, destination, row):
        """附加信息列表拖拽排序后刷新（无序号要求，只需刷新列表）"""
        self._commit_pending_additional_title_edit()
        self._save_additional_text_force()
        self._load_additional_list()

    def _commit_pending_additional_title_edit(self):
        """强制提交正在编辑的附加信息标题"""
        additional_list = self.ui.list_additional
        current_item = additional_list.currentItem()

        if current_item and additional_list.isPersistentEditorOpen(current_item):
            additional_list.commitData.emit(additional_list.itemWidget(current_item))
            additional_list.closePersistentEditor(current_item)
            QApplication.processEvents()
            self._save_additional_title_from_item(current_item)

    def _save_additional_title_from_item(self, item):
        """从列表项保存附加信息标题到数据库"""
        info_id = item.data(Qt.UserRole)
        if not info_id:
            return

        info_obj = self.db.get(AdditionalInformation, info_id)
        if not info_obj:
            return

        new_title = item.text().strip()
        if not new_title:
            new_title = "无标题"

        if info_obj.title != new_title:
            info_obj.title = new_title
            self.db.update(info_obj, {"title": new_title})

    def _on_additional_text_changed(self):
        """附加信息文本框内容变化，触发自动保存"""
        if not self._current_editing_additional:
            return

        if self.additional_save_timer.isActive():
            self.additional_save_timer.stop()
        self.additional_save_timer.start(1000)

    def _auto_save_additional_content(self):
        """自动保存附加信息内容"""
        self._save_additional_text_force()

    def _save_additional_text_force(self):
        """强制保存当前附加信息文本框的内容"""
        if not self._current_editing_additional:
            return

        if not hasattr(self.ui, 'add_info_text'):
            return

        current_text = self.ui.add_info_text.toPlainText()
        if self._current_editing_additional.text != current_text:
            self._current_editing_additional.text = current_text
            self.db.update(self._current_editing_additional, {"text": current_text})

    def add_additional_info(self):
        """新增附加信息 - 不弹窗，直接创建默认标题"""
        # 先保存当前正在编辑的
        self._save_additional_text_force()

        # 直接创建默认标题的新条目
        new_info = AdditionalInformation(
            title="新建附加信息",
            text=""
        )
        saved_obj = self.db.add(new_info)

        # 刷新列表
        self._load_additional_list()

        # 选中刚创建的项
        if hasattr(self.ui, 'list_additional'):
            list_widget = self.ui.list_additional
            for i in range(list_widget.count()):
                item = list_widget.item(i)
                if item.data(Qt.UserRole) == saved_obj.id:
                    list_widget.setCurrentItem(item)
                    self._on_additional_item_clicked(item)
                    # 自动进入标题编辑模式，方便用户修改标题
                    QApplication.processEvents()
                    list_widget.editItem(item)
                    break

    def delete_additional_info(self):
        """删除附加信息"""
        if not hasattr(self.ui, 'list_additional'):
            return

        if not self._current_editing_additional:
            QMessageBox.information(self.parent_window, "提示", "请先选择要删除的条目")
            return

        if QMessageBox.question(
                self.parent_window, "确认删除", "确定要删除这条附加信息吗？此操作不可恢复！",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        ) != QMessageBox.StandardButton.Yes:
            return

        deleted_id = self._current_editing_additional.id
        current_row = self.ui.list_additional.currentRow()

        # 从数据库删除
        self.db.delete(AdditionalInformation, deleted_id)

        # 清空状态
        self._current_editing_additional = None
        if hasattr(self.ui, 'add_info_text'):
            self.ui.add_info_text.clear()

        # 刷新列表
        self._load_additional_list()

        # 尝试选中相邻项
        new_count = self.ui.list_additional.count()
        if new_count > 0:
            new_row = min(current_row, new_count - 1)
            new_item = self.ui.list_additional.item(new_row)
            if new_item:
                self.ui.list_additional.setCurrentItem(new_item)
                self.ui.list_additional.scrollToItem(new_item, QAbstractItemView.PositionAtCenter)
                self._on_additional_item_clicked(new_item)

    # ================== AI 模块业务 ==================
    def _clear_selected_chapters(self):
        """清空已选章节列表并更新按钮文字"""
        self.ai_selected_chapter_ids = []
        if hasattr(self.ui, 'btn_select_chapters'):
            self.ui.btn_select_chapters.setText("📚 选择章节 (0)")

    def _open_chapter_selector(self):
        """打开章节选择弹窗"""
        if not self.current_book:
            QMessageBox.warning(self.parent_window, "提示", "请先打开一本小说！")
            return

        chapters = [c for c in self.db.list(ChapterText) if c.novel_id == self.current_book.id]
        chapters.sort(key=lambda x: x.chapter_number)

        if not chapters:
            QMessageBox.information(self.parent_window, "提示", "当前小说暂无章节。")
            return

        dialog = ChapterSelectionDialog(
            chapters=chapters,
            selected_ids=self.ai_selected_chapter_ids,
            parent=None
        )

        if dialog.exec() == QDialog.Accepted:
            self.ai_selected_chapter_ids = dialog.get_selected_ids()
            count = len(self.ai_selected_chapter_ids)
            self.ui.btn_select_chapters.setText(f"📚 已选 {count} 个章节")
            print(f"已选章节 IDs: {self.ai_selected_chapter_ids}")

    def _load_role_checkboxes(self, role_type='core'):
        """
        动态加载角色勾选框
        :param role_type: 'core' (核心) 或 'trick' (龙套)
        """
        if not self.current_book:
            return

        if role_type == 'core':
            roles = self.db.query(Role, novel_id=self.current_book.id)
            container = self.ui.frame_core_roles.findChild(QVBoxLayout)  # 获取布局
            target_list_var = self.ai_selected_core_role_ids
            setattr(self, '_temp_target_list', self.ai_selected_core_role_ids)  # 临时引用用于闭包
        else:
            roles = self.db.query(RoleTrick, novel_id=self.current_book.id)
            container = self.ui.frame_extra_roles.findChild(QVBoxLayout)
            target_list_var = self.ai_selected_trick_role_ids
            setattr(self, '_temp_target_list', self.ai_selected_trick_role_ids)

        if not container:
            print(f"Error: Cannot find layout for {role_type} roles frame.")
            return

        # 清空旧控件 (保留标题 Label)
        while container.count() > 1:
            item = container.takeAt(1)
            if item.widget():
                item.widget().deleteLater()

        if not roles:
            lbl = QLabel("暂无角色")
            lbl.setStyleSheet("color: gray; font-style: italic; font-size: 10pt;")
            container.addWidget(lbl)
            return

        container.setSpacing(2)
        current_selected_ids = self.ai_selected_core_role_ids if role_type == 'core' else self.ai_selected_trick_role_ids

        for role in roles:
            cb = QCheckBox(role.name)
            cb.setProperty("role_id", role.id)  # 存储 ID
            cb.setProperty("role_type", role_type)

            if role.id in current_selected_ids:
                cb.setChecked(True)

            cb.setStyleSheet("QCheckBox { font-size: 10pt; padding: 2px; }")
            cb.stateChanged.connect(
                lambda state, rid=role.id, rtype=role_type: self._on_role_checkbox_changed(state, rid, rtype))
            container.addWidget(cb)

    def _on_role_checkbox_changed(self, state, role_id, role_type):
        """处理角色勾选状态变化"""
        if role_type == 'core':
            target_list = self.ai_selected_core_role_ids
        else:
            target_list = self.ai_selected_trick_role_ids

        if state == Qt.CheckState.Checked.value:
            if role_id not in target_list:
                target_list.append(role_id)
        else:
            if role_id in target_list:
                target_list.remove(role_id)

    def refresh_ai_config_panel(self):
        """
        当切换书籍或需要刷新 AI 面板时调用
        重置选择状态并重新加载角色列表
        """
        self.ai_selected_chapter_ids = []
        self.ai_selected_core_role_ids = []
        self.ai_selected_trick_role_ids = []

        if hasattr(self.ui, 'btn_select_chapters'):
            self.ui.btn_select_chapters.setText("📚 自定义章节")

        if hasattr(self.ui, 'plainTextEdit_ai_guidance'):
            self.ui.plainTextEdit_ai_guidance.clear()

        self._load_role_checkboxes('core')
        self._load_role_checkboxes('trick')

    def _get_current_template(self):
        """获取当前选中的模板对象"""
        combo = self.ui.comboBox_ai_templates
        current_index = combo.currentIndex()
        if current_index <= 0:  # 0 是默认的"选择提示词模板"
            return None
        return combo.itemData(current_index)

    def _use_selected_template(self):
        # 先退出已有的 AI 模式
        self._exit_ai_display_mode(preserve_content=False)

        template = self._get_current_template()
        if not template:
            QMessageBox.information(self.parent_window, "提示", "请先选择一个模板！")
            return

        if not self._current_editing_chapter:
            QMessageBox.warning(self.parent_window, "警告", "请先选中一个章节！")
            return
        current_chapter_text = ""

        if template.name == ServiceRun.PROMPTS_TEMPLATE_PROFILE:
            current_chapter_text = getattr(self._current_editing_chapter, 'text', "") or ""
            if not current_chapter_text.strip():
                QMessageBox.warning(self.parent_window, "警告", "当前章节正文为空，无法提取简介！请先填写正文。")
                return
            if self.view_mode != 'profile':
                self.toggle_view_mode()

            # ==== 修复开始 ====
            # 设置 AI 模式标志
            self.ai_mode_active = True
            self.ai_generated_content = ""

            # 备份原始内容
            if self.view_mode == 'text':
                self.original_content_for_ai = self._current_editing_chapter.text or ""
            else:
                self.original_content_for_ai = self._current_editing_chapter.profile or ""

            self.ui.btn_ai_show.setEnabled(True)
            self.ui.btn_ai_show.setStyleSheet("background-color: #ffaa00;")
            self.ui.btn_ai_show.setText("显示原始内容")
            # ==== 修复结束 ====

            messages = [
                {"role": "system", "content": template.content},
                {"role": "user", "content": current_chapter_text}
            ]
            self._target_widget = self.ui.plainTextEdit_novel_content
            self._target_widget.clear()
        else:
            # 非简介模板逻辑保持不变
            self.ai_mode_active = True
            self.ai_display_mode = True
            self.ai_generated_content = ""

            if self._current_editing_chapter:
                if self.view_mode == 'text':
                    self.original_content_for_ai = self._current_editing_chapter.text or ""
                else:
                    self.original_content_for_ai = self._current_editing_chapter.profile or ""
            else:
                self.original_content_for_ai = ""

            self.ui.plainTextEdit_novel_content.clear()
            self.ui.btn_ai_show.setEnabled(True)
            self.ui.btn_ai_show.setStyleSheet("background-color: #ffaa00;")
            self.ui.btn_ai_show.setText("显示原始内容")

            c_ids = self.ai_selected_chapter_ids
            cr_ids = self.ai_selected_core_role_ids
            r_ids = self.ai_selected_trick_role_ids
            other = self.ui.plainTextEdit_ai_guidance.toPlainText()

            # 角色资料拼接逻辑
            role_txt = ''
            if cr_ids or r_ids:
                role_txt += "# 角色资料\n"
                for rid in cr_ids:
                    r = self.db.get(Role, rid)
                    if r: role_txt += f"## 核心角色：{r.name}\n{r.to_str()}\n"
                for rid in r_ids:
                    r = self.db.get(RoleTrick, rid)
                    if r: role_txt += f"## 龙套角色：{r.name}\n{r.to_str()}\n"

            chapter_txt = ''
            if c_ids:
                chapter_txt += "# 章节资料\n"
                db_chapters = {c.id: c for c in self.db.query(ChapterText, novel_id=self.current_book.id)}
                for chap_id in c_ids:
                    chap = db_chapters.get(chap_id)
                    chapter_txt += f"## 第{chap.chapter_number}章 {chap.title} \n{chap.text}\n"

            sys_txt = f"""
            \n#============你的职责/身份============#\n
            \n{template.content}
            \n#============资料库============#\n
            \n{chapter_txt}
            \n{role_txt}
            """

            messages = [
                {"role": "system", "content": sys_txt},
                {"role": "user", "content": other}
            ]
            self._target_widget = self.ui.plainTextEdit_novel_content

        # UI 状态预置（这部分应该移到条件外部，确保所有情况都执行）
        btn = self.ui.btn_use_temp
        self._original_btn_text = btn.text()
        btn.setEnabled(False)
        btn.setText("生成中...")

        # 启动线程
        self._ai_worker = AIWorker(messages)
        self._ai_worker.chunk_ready.connect(self._on_ai_chunk_received)
        self._ai_worker.finished_signal.connect(lambda t_name=template.name: self._on_ai_stream_finished(t_name))
        self._ai_worker.error_occurred.connect(lambda err: self._on_ai_error(err))
        self._ai_worker.start()
        self.ui.btn_stop.setEnabled(True)

    def _on_ai_chunk_received(self, chunk):
        """
        槽函数：每收到一个字执行一次（运行在主线程）
        """
        self._is_ai_writing = True
        try:
            if self.ai_mode_active:
                print(chunk)
                self.ai_generated_content += chunk
                self._target_widget.insertPlainText(chunk)
                scrollbar = self._target_widget.verticalScrollBar()
                scrollbar.setValue(scrollbar.maximum())
        finally:
            self._is_ai_writing = False

    def _on_ai_stream_finished(self, template_name, user_text=''):
        """
        槽函数：流式传输结束后执行
        """
        val = ''
        if template_name == ServiceRun.PROMPTS_TEMPLATE_TEXT:
            btn = self.ui.btn_chapter
            # 保存对话
            self.db.add(ChatLogs(novel_id=self.current_book.id, chat_role='user', chat_text = user_text))
            self.db.add(ChatLogs(novel_id=self.current_book.id, chat_role='assistant', chat_text = self.ai_generated_content))
            val = "text"
        else:
            btn = self.ui.btn_use_temp
            val = "profile"
        btn.setEnabled(True)
        btn_txt = self._original_btn_text
        btn.setText(btn_txt)

        if not self._current_editing_chapter:
            return

        full_content = self.ai_generated_content

        if template_name == ServiceRun.PROMPTS_TEMPLATE_PROFILE or template_name == ServiceRun.PROMPTS_TEMPLATE_TEXT:
            # 保存到数据库
            self.db.update(self._current_editing_chapter, {val: full_content})
            # 更新 UI
            self._update_current_chapter_color()
            # 如果需要刷新左侧列表或其他关联 UI，在这里调用
            current_item = self.ui.listWidget_chapters.currentItem()
            if current_item:
                pass

    def stop_ai_generation(self):
        """处理停止按钮点击事件"""
        if hasattr(self, '_ai_worker') and self._ai_worker is not None:
            # 1. 通知线程停止
            self._ai_worker.stop()

            btn = self.ui.btn_use_temp
            stop_btn = self.ui.btn_stop
            btn.setEnabled(True)
            if hasattr(self, '_original_btn_text'):
                btn.setText(self._original_btn_text)
            stop_btn.setEnabled(False)

            # 3. 标记停止写入
            self._is_ai_writing = False
            print("用户已手动停止 AI 生成")

    def _on_ai_manual_save(self):
        """手动保存 AI 输出内容"""
        template = self._get_current_template()
        template_name = template.name
        content = self.ui.plainTextEdit_novel_content.toPlainText()
        raw_blocks = content.split('@')
        current_novel_id = self.current_book.id
        saved_count = 0
        try:
            for block in raw_blocks:
                block = block.strip()
                if not block:
                    continue
                # 2. 解析 key: value
                data_dict = {}
                lines = block.split('\n')
                for line in lines:
                    line = line.strip()
                    if not line or ':' not in line and '：' not in line:
                        continue

                    # 兼容中文冒号和英文冒号
                    separator = ':' if ':' in line else '：'
                    # 只分割第一个冒号，防止 value 中包含冒号
                    parts = line.split(separator, 1)

                    if len(parts) == 2:
                        key = parts[0].strip()
                        value = parts[1].strip()
                        data_dict[key] = value

                if not data_dict.get('name'):
                    # 如果没有名字，视为无效数据跳过
                    continue

                # 3. 根据模板类型实例化不同的模型
                obj = None
                if template_name == ServiceRun.PROMPTS_TEMPLATE_CORE_ROLE or template_name == ServiceRun.PROMPTS_TEMPLATE_ROLE_STATUS:
                    obj = Role(
                        novel_id=current_novel_id,
                        name=data_dict.get('name'),
                        role_type="核心角色",  # 默认类型，可根据需要修改
                        age=data_dict.get('age'),
                        gender=data_dict.get('gender'),
                        looks=data_dict.get('looks'),
                        character=data_dict.get('character'),
                        values=data_dict.get('values'),
                        latestStatus=data_dict.get('latestStatus'),
                        other=data_dict.get('other'),
                        icon=""  # 头像留空或生成默认路径
                    )
                elif template_name == ServiceRun.PROMPTS_TEMPLATE_TRICK_ROLE:
                    obj = RoleTrick(
                        novel_id=current_novel_id,
                        name=data_dict.get('name'),
                        looks=data_dict.get('looks'),
                        role_function=data_dict.get('role_function'),  # 复用性格描述作为功能特点
                        chapters_appear=data_dict.get('chapters_appear'),  # 尝试复用最新状态作为出现章节，或留空
                        other=data_dict.get('other')
                    )

                if obj:
                    if template_name == ServiceRun.PROMPTS_TEMPLATE_ROLE_STATUS:
                        old_role = self.db.query(Role, name=obj.name)[0]
                        self.db.update(old_role, dict(obj))
                    else:
                        self.db.add(obj)
                    saved_count += 1

            QMessageBox.information(self.parent_window, "提示", "同步成功！一共" + str(saved_count) + "条数据")
        except Exception as e:
            print(f"保存角色失败：{str(e)}")

    def _on_ai_error(self, error_msg):
        """
        槽函数：处理错误
        """
        btn = self.ui.btn_use_temp
        btn.setEnabled(True)
        btn.setText(self._original_btn_text)
        self._exit_ai_display_mode(preserve_content=False)  # 恢复原始内容
        QMessageBox.critical(self.parent_window, "AI 错误", f"生成中断:\n{error_msg}")

    def _preview_selected_template(self):
        """预览选中模板的详细内容"""
        template = self._get_current_template()
        if not template:
            QMessageBox.information(self.parent_window, "提示", "请先选择一个模板！")
            return

        from PySide6.QtWidgets import QDialog, QVBoxLayout, QTextEdit, QPushButton, QHBoxLayout
        dialog = QDialog(self.parent_window)
        dialog.setWindowTitle(f"预览模板：{template.name}")
        dialog.setMinimumSize(500, 400)
        layout = QVBoxLayout()
        text_edit = QTextEdit()
        text_edit.setPlainText(template.content)
        text_edit.setReadOnly(True)
        layout.addWidget(text_edit)
        btn_layout = QHBoxLayout()
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dialog.close)
        btn_layout.addStretch()
        btn_layout.addWidget(close_btn)
        layout.addLayout(btn_layout)
        dialog.setLayout(layout)
        dialog.exec()

    def _load_ai_templates(self):
        """加载提示词模板到下拉框"""
        combo = self.ui.comboBox_ai_templates
        combo.clear()
        combo.addItem("选择提示词模板", None)

        templates = self.db.list(PromptTemplate)
        for tpl in templates:
            combo.addItem(tpl.name, tpl)

        if len(templates) > 0:
            combo.setCurrentIndex(1)

    def toggle_ai_chat(self):
        """显示/隐藏 AI 模块"""
        if not self.is_ai_chat_visible:
            self.ui.ai_chat_frame.setMaximumWidth(400)
            self.ui.ai_chat_frame.setMinimumWidth(300)
            self.is_ai_chat_visible = True
        else:
            self.ui.ai_chat_frame.setMaximumWidth(0)
            self.ui.ai_chat_frame.setMinimumWidth(0)
            self.is_ai_chat_visible = False

    # ---------- AI 展示模式切换 ----------
    def _toggle_ai_display(self):
        """点击 btn_ai_show 切换显示 AI 生成内容 / 原始内容"""
        if not self.ai_mode_active:
            return

        if self.ai_display_mode:
            # 当前显示 AI，切回原始内容
            self.ui.plainTextEdit_novel_content.setPlainText(self.original_content_for_ai)
            self.ai_display_mode = False
            self.ui.btn_ai_show.setText("显示 AI 内容")
        else:
            # 当前显示原始内容，切回 AI 生成内容
            if self.ai_generated_content:
                self.ui.plainTextEdit_novel_content.setPlainText(self.ai_generated_content)
                self.ai_display_mode = True
                self.ui.btn_ai_show.setText("显示原始内容")

    def _exit_ai_display_mode(self, preserve_content=False):
        """退出 AI 展示模式，可保留当前编辑器内容作为新的原始内容"""
        if not self.ai_mode_active:
            return

        if not preserve_content:
            # 恢复编辑器内容为进入 AI 模式前的原始内容
            if self._current_editing_chapter:
                self.ui.plainTextEdit_novel_content.setPlainText(self.original_content_for_ai)
        else:
            # 保留当前编辑器内容，并将其设为新的原始内容（用户手动编辑后）
            current_text = self.ui.plainTextEdit_novel_content.toPlainText()
            self.original_content_for_ai = current_text

        self.ai_mode_active = False
        self.ai_display_mode = False
        self.ui.btn_ai_show.setEnabled(False)
        self.ui.btn_ai_show.setStyleSheet("")
        self.ui.btn_ai_show.setText("AI 展示")
        self.ai_generated_content = ""

    # ================== 其他功能模块 (角色/模板/生成) ==================
    def chapter_generated(self):
        """小说章节生成按钮窗口"""
        if not self.current_book:
            return
        # 先退出已有的 AI 模式
        self._exit_ai_display_mode(preserve_content=False)
        role = self.db.query(Role, novel_id=self.current_book.id)
        role_trick = self.db.query(RoleTrick, novel_id=self.current_book.id)
        chapter_list = self.db.query(ChapterText, novel_id=self.current_book.id)
        templates = self.db.list(PromptTemplate)

        dlg = GenerationConfigDialog(
            novel_obj=self.current_book,
            chapters_list=chapter_list,
            templates_list=templates,
            core_roles=role,
            trick_roles=role_trick
        )
        dlg.config_confirmed.connect(lambda res, is_preview: self.chapter_confirmed(res, is_preview, dlg))
        dlg.exec()

    def chapter_confirmed(self, res, is_preview, dlg):
        ai_txt = "#==================小说知识库=====================#\n"
        ai_txt += "**重要说明**: 《小说知识库》内容仅作为内部参考，是作为写作的基石，是给作者而非读者，严禁在正文中提及设定文档中的一些设定内容。\n\n"

        ctx = res['novel_context']
        if any([ctx.get('power_system'), ctx.get('world_view'), ctx.get('synopsis')]):
            ai_txt += f"# 小说核心设定（{self.current_book.title}）\n"
            if ctx.get('synopsis'): ai_txt += f"## 节奏规划\n{self.current_book.info}\n"
            if ctx.get('world_view'): ai_txt += f"## 大背景信息\n{self.current_book.world}\n"
            if ctx.get('power_system'): ai_txt += f"## 战力相关信息\n{self.current_book.power_system}\n"
            if ctx.get('other_settings'): ai_txt += f"## 其他重要信息\n{self.current_book.other_settings}\n"

        # 参与角色
        core_ids = res.get("core_roles", [])
        trick_ids = res.get("trick_roles", [])
        if core_ids or trick_ids:
            ai_txt += "# 参与角色\n"
            for rid in core_ids:
                r = self.db.get(Role, rid)
                if r: ai_txt += f"## 核心角色：{r.name}\n{r.to_str()}\n"
            for rid in trick_ids:
                r = self.db.get(RoleTrick, rid)
                if r: ai_txt += f"## 龙套角色：{r.name}\n{r.to_str()}\n"

        # 涉及章节
        chapters = res.get('chapters', {})
        if chapters:
            ai_txt += "# 小说章节参考\n"
            db_chapters = {c.id: c for c in self.db.query(ChapterText, novel_id=self.current_book.id)}
            items_to_process = []
            for chap_id, mode in chapters.items():
                chap = db_chapters.get(chap_id)
                if chap:
                    items_to_process.append((chap, mode))
            items_to_process.sort(key=lambda x: x[0].chapter_number)
            for chap, mode in items_to_process:
                content = chap.text if mode == 'text' else chap.profile
                flag = '正文' if mode == 'text' else '简述'
                ai_txt += f"## 第{chap.chapter_number}章 {chap.title} ({flag})\n{content}\n"



        template = self.db.get(PromptTemplate, res['template_id'])
        ai_txt += """\n#==================写作手册=====================#"""
        ai_txt += """\n# **手册说明**："""
        ai_txt += """\n\t 以下是用户给你提供的写作手册，你或许将化身为某个作家，或者拥有某些技能，用这些技能配合知识库进行小说创作"""
        ai_txt += f"""\n## 写手指导:"""
        ai_txt += f"""\n{template.content}"""

        ai_txt += "\n#==================工作流程=====================#\n"
        ai_txt += "1. 首先阅读《小说知识库》开头的“核心设定”部分，并严格遵守。\n"
        ai_txt += "2. 然后阅读《写作手册》中的风格要求。\n"
        ai_txt += "3. 最后根据《需要生成信息》中的目标，并参考《小说知识库》中与当前章节相关的细节进行创作。\n"


        this_txt = '\n#==================需要生成信息=====================#\n'
        if self._current_editing_chapter:
            ch = self._current_editing_chapter
            title_str = f"第{ch.chapter_number}章 {ch.title}"
            content_str = ch.text if self.view_mode == 'text' else ch.profile
            this_txt += f"{title_str}\n{content_str}\n"
        else:
            QMessageBox.warning(self.parent_window, "提示",
                                "填写要生产的内容")
            return

        if is_preview:
            dlg.show_preview(ai_txt+"\n"+this_txt)
        else:
            target_chapter = self._current_editing_chapter
            if not target_chapter:
                QMessageBox.warning(self.parent_window, "提示",
                                    "请在左侧列表中选中一个章节以填入生成内容，或先新建章节。")
                return
            dlg.setEnabled(False)

            # --- 新增开始：激活 AI 模式标志 ---
            self.ai_mode_active = True
            self.ai_generated_content = ""
            # 如果需要支持“显示原始内容/显示AI内容”切换，还需备份原始内容
            if self._current_editing_chapter:
                if self.view_mode == 'text':
                    self.original_content_for_ai = self._current_editing_chapter.text or ""
                else:
                    self.original_content_for_ai = self._current_editing_chapter.profile or ""
            else:
                self.original_content_for_ai = ""
            # 可选：启用停止按钮和显示切换按钮
            self.ui.btn_stop.setEnabled(True)
            if hasattr(self.ui, 'btn_ai_show'):
                self.ui.btn_ai_show.setEnabled(True)
            # --- 新增结束 ---
            messages = [
                {"role": "system", "content": ai_txt},
                {"role": "user", "content": this_txt}
            ]
            self._target_widget = self.ui.plainTextEdit_novel_content
            self._target_widget.clear()
            btn = self.ui.btn_chapter
            self._original_btn_text = btn.text()
            btn.setEnabled(False)
            btn.setText("生成中...")
            # 启动线程
            self._ai_worker = AIWorker(messages)
            self._ai_worker.chunk_ready.connect(self._on_ai_chunk_received)
            def get_after_substring(text, substring):
                """获取指定子字符串后面的所有内容"""
                if substring in text:
                    return text.split(substring, 1)[-1]
                return text
            self._ai_worker.finished_signal.connect(lambda: self._on_ai_stream_finished(template.name, get_after_substring(this_txt, "#==================需要生成信息=====================#")))
            self._ai_worker.error_occurred.connect(lambda err: self._on_ai_error(err))
            self._ai_worker.start()


    def promp_management(self):
        res = self.db.list(PromptTemplate)
        dlg = PromptTemplateManagerDialog(templates=res)
        dlg.template_saved.connect(lambda r: self.prompt_save(r, dlg))
        dlg.template_deleted.connect(lambda i: self.prompt_delete(i, dlg))
        dlg.exec()

    def prompt_save(self, res, dlg):
        if res.get('id'):
            self.db.update(PromptTemplate(id=res['id']), res)
        else:
            self.db.add(PromptTemplate(**res))
        dlg.on_save_success(res)
        self._load_ai_templates()

    def prompt_delete(self, id, dlg):
        self.db.delete(PromptTemplate, id)
        dlg.on_delete_success()

    def role_management(self):
        if not self.current_book:
            return

        roles = self.db.query(Role, novel_id=self.current_book.id)
        tricks = self.db.query(RoleTrick, novel_id=self.current_book.id)
        mock_roles = [r.model_dump() for r in (roles + tricks)]

        dlg = RoleManagerDialog(self.current_book.id, roles=mock_roles)
        dlg.role_saved.connect(lambda r: self._save_roles(r, dlg))
        dlg.role_deleted.connect(lambda i, t: self._delete_roles(i, t, dlg))
        dlg.exec()

    def _delete_roles(self, id, is_trick, dlg):
        cls = RoleTrick if is_trick else Role
        res = self.db.delete(cls, id)
        dlg.success_delete(res)

    def _save_roles(self, data, dlg):
        if data.get('id'):
            cls = Role if 'role_type' in data else RoleTrick
            res = self.db.update(cls(id=data['id']), data)
        else:
            cls = Role if 'role_type' in data else RoleTrick
            res = self.db.add(cls(**data))
        dlg.success_save(res)

    # ================== 新增：字体/边距设置相关方法 ==================
    def _init_editor_style(self):
        """设置编辑器样式，不包含任何字体设置，以便 setFont 生效【修复版】"""
        style = """
        QTextEdit {
            background-color: #282a36;
            color: #f8f8f2;
            border: 1px solid #44475a;
            border-radius: 6px;
            padding: 12px;
            selection-background-color: #44475a;
            selection-color: #f8f8f2;
        }
        QTextEdit:focus {
            border: 1px solid #6272a4;
        }
        QScrollBar:vertical {
            border: none;
            background: #282a36;
            width: 12px;
            margin: 0px;
        }
        QScrollBar::handle:vertical {
            background: #44475a;
            min-height: 20px;
            border-radius: 6px;
        }
        QScrollBar::handle:vertical:hover {
            background: #6272a4;
        }
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            height: 0px;
        }
        """
        editors = []
        if hasattr(self.ui, 'plainTextEdit_novel_content'):
            editors.append(self.ui.plainTextEdit_novel_content)
        if hasattr(self.ui, 'add_info_text'):
            editors.append(self.ui.add_info_text)

        # 遍历列表，统一应用样式和基础设置
        for editor in editors:
            editor.setStyleSheet(style)
            editor.setAcceptRichText(False)  # 禁止富文本粘贴，保持纯文本格式
            editor.setUndoRedoEnabled(True)

            # 【新增】设置文档的默认文本选项，确保格式一致性
            from PySide6.QtGui import QTextDocument
            doc = editor.document()
            doc.setUseDesignMetrics(True)

    def _apply_font(self):
        """应用当前字体族和大小到所有相关编辑器【修复版】"""
        font_family = self.font_combo.currentText()
        font_size = self.font_size_slider.value()

        # 创建新字体对象
        new_font = QFont(font_family, font_size)

        # 获取所有需要同步字体的编辑器列表
        editors = []
        if hasattr(self.ui, 'plainTextEdit_novel_content'):
            editors.append(self.ui.plainTextEdit_novel_content)
        if hasattr(self.ui, 'add_info_text'):
            editors.append(self.ui.add_info_text)

        for editor in editors:
            # 1. 设置编辑器自身的默认字体
            editor.setFont(new_font)

            # 【关键修复】设置当前字符格式，确保新输入的文本使用正确字体
            char_format = QTextCharFormat()
            char_format.setFont(new_font)
            editor.setCurrentCharFormat(char_format)

            # 2. 强制更新整个文档的默认字符格式，防止旧格式残留
            cursor = editor.textCursor()
            cursor.beginEditBlock()
            cursor.select(QTextCursor.Document)

            # 创建一个字符格式对象并设置字体
            doc_char_format = QTextCharFormat()
            doc_char_format.setFont(new_font)

            # 合并字符格式到选中的文本（即全文）
            cursor.mergeCharFormat(doc_char_format)
            cursor.endEditBlock()

            # 3. 恢复光标位置（避免选中状态）
            cursor.clearSelection()
            # 将光标移到文档末尾（新建章节时通常是空文档，这无所谓）
            cursor.movePosition(QTextCursor.End)
            editor.setTextCursor(cursor)

            # 4. 强制刷新视图
            editor.viewport().update()
            editor.repaint()

    def _load_and_apply_settings(self):
        """从 QSettings 加载所有设置并应用到控件和编辑器"""
        # 字体名称
        font_family = self.settings.value("font_family", "Segoe UI")
        index = self.font_combo.findText(font_family)
        if index >= 0:
            self.font_combo.setCurrentIndex(index)
        else:
            self.font_combo.setCurrentIndex(0)

        # 字体大小
        font_size = int(self.settings.value("font_size", 12))
        self.font_size_slider.setValue(font_size)

        # 应用字体
        self._apply_font()

        # 行间距
        line_spacing = int(self.settings.value("line_spacing", 20))
        self.spacing_slider.setValue(line_spacing)
        self._on_line_spacing_changed(line_spacing)

        # 左右边距
        margin = int(self.settings.value("margin", 20))
        self.margin_slider.setValue(margin)
        self._on_margin_changed(margin)

    def _on_font_family_changed(self, index):
        """字体族改变"""
        self._apply_font()
        self.settings.setValue("font_family", self.font_combo.currentText())

    def _on_font_size_changed(self, value):
        """字体大小改变"""
        self.font_size_label.setText(str(value))
        self._apply_font()
        self.settings.setValue("font_size", value)

    def _on_line_spacing_changed(self, value):
        """行间距改变（单位：像素）"""
        self.line_spacing_label.setText(str(value))
        self._apply_line_spacing(value)
        self.settings.setValue("line_spacing", value)

    def _apply_line_spacing(self, spacing):
        """应用行间距到所有相关编辑器"""
        # 【修改点 3】获取所有需要同步行间距的编辑器列表
        editors = []
        if hasattr(self.ui, 'plainTextEdit_novel_content'):
            editors.append(self.ui.plainTextEdit_novel_content)
        if hasattr(self.ui, 'add_info_text'):
            editors.append(self.ui.add_info_text)

        for editor in editors:
            cursor = editor.textCursor()

            # 保存当前光标位置，避免应用格式后光标乱跳
            original_position = cursor.position()

            cursor.beginEditBlock()
            cursor.select(QTextCursor.Document)

            block_format = QTextBlockFormat()
            # 使用整数 2（固定行高）
            block_format.setLineHeight(float(spacing), 2)

            cursor.mergeBlockFormat(block_format)
            cursor.endEditBlock()

            # 应用完格式后，清除选区，恢复光标位置
            cursor.clearSelection()
            cursor.setPosition(original_position)
            editor.setTextCursor(cursor)

            # 强制刷新
            editor.viewport().update()
            editor.repaint()

    def _on_margin_changed(self, value):
        """左右边距改变"""
        self.margin_label.setText(str(value))

        # 【修改点 4】获取所有需要同步边距的编辑器列表
        editors = []
        if hasattr(self.ui, 'plainTextEdit_novel_content'):
            editors.append(self.ui.plainTextEdit_novel_content)
        if hasattr(self.ui, 'add_info_text'):
            editors.append(self.ui.add_info_text)

        for editor in editors:
            editor.setViewportMargins(value, 0, value, 0)
            editor.viewport().update()
            editor.repaint()

        self.settings.setValue("margin", value)


class ClickableFrame(QFrame):
    """可点击且支持选中状态切换的卡片框架"""
    clicked_signal = Signal(object)
    double_clicked_signal = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._selected = False
        self._normal_style = ""
        self._selected_style = ""
        self.setMouseTracking(True)
        self.setFixedSize(150, 200)

    def setClickStyles(self, normal: str, selected: str):
        self._normal_style = normal
        self._selected_style = selected
        self._update_style()

    def _update_style(self):
        style = self._selected_style if self._selected else self._normal_style
        self.setStyleSheet(f"QFrame {{ {style} }}")

    def set_selected(self, selected: bool):
        if self._selected != selected:
            self._selected = selected
            self._update_style()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._selected = not self._selected
            self._update_style()
            self.clicked_signal.emit(self)
            event.accept()
        else:
            super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.double_clicked_signal.emit()
            event.accept()
        else:
            super().mouseDoubleClickEvent(event)


class AIWorker(QThread):
    """
    专门用于在子线程执行 AI 请求的工人线程
    【已更新】：支持外部停止信号
    """
    result_ready = Signal(str)
    chunk_ready = Signal(str)
    finished_signal = Signal()
    error_occurred = Signal(str)

    def __init__(self, messages):
        super().__init__()
        self.messages = messages
        self._stop_flag = False  # 新增：停止标志

    def stop(self):
        """外部调用此方法来请求停止"""
        self._stop_flag = True

    def run(self):
        try:
            from uitl.ai_char_util import DeepSeekClient
            client = DeepSeekClient(config_path='config.yaml')
            # 遍历生成器
            for chunk in client.chat_stream(self.messages):
                # 【关键检查】：每次收到数据前检查是否被要求停止
                if self._stop_flag:
                    print("AIWorker: 收到停止指令，中断生成。")
                    break  # 跳出循环，触发 finally 中的 stream.close()
                if chunk:
                    self.chunk_ready.emit(chunk)
            # 正常结束或被停止都发出结束信号
            self.finished_signal.emit()
        except Exception as e:
            # 如果是因为停止导致的异常，可以选择静默处理，或者根据需求报错
            if not self._stop_flag:
                self.error_occurred.emit(str(e))
            else:
                # 被主动停止，视为正常结束流程的一部分，不再报错误弹窗
                self.finished_signal.emit()
