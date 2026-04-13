# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainLdALft.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QPlainTextEdit,
    QPushButton, QScrollArea, QSizePolicy, QSlider,
    QSpacerItem, QStackedWidget, QTextEdit, QVBoxLayout,
    QWidget)
from .resources_rc import *

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 720)
        MainWindow.setMinimumSize(QSize(940, 560))
        self.styleSheet = QWidget(MainWindow)
        self.styleSheet.setObjectName(u"styleSheet")
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.styleSheet.setFont(font)
        self.styleSheet.setStyleSheet(u"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"\n"
"SET APP STYLESHEET - FULL STYLES HERE\n"
"DARK THEME - DRACULA COLOR BASED\n"
"\n"
"///////////////////////////////////////////////////////////////////////////////////////////////// */\n"
"\n"
"QWidget{\n"
"	color: rgb(221, 221, 221);\n"
"	font: 10pt \"Segoe UI\";\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Tooltip */\n"
"QToolTip {\n"
"	color: #ffffff;\n"
"	background-color: rgba(33, 37, 43, 180);\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"	background-image: none;\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 2px solid rgb(255, 121, 198);\n"
"	text-align: left;\n"
"	padding-left: 8px;\n"
"	margin: 0px;\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Bg App */\n"
"#bgApp {	\n"
"	background"
                        "-color: rgb(40, 44, 52);\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Left Menu */\n"
"#leftMenuBg {	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"#topLogo {\n"
"	background-color: rgb(33, 37, 43);\n"
"	background-image: url(:/images/images/images/PyDracula.png);\n"
"	background-position: centered;\n"
"	background-repeat: no-repeat;\n"
"}\n"
"#titleLeftApp { font: 63 12pt \"Segoe UI Semibold\"; }\n"
"#titleLeftDescription { font: 8pt \"Segoe UI\"; color: rgb(189, 147, 249); }\n"
"\n"
"/* MENUS */\n"
"#topMenu .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color: transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#topMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#topMenu .QPushButton:pressed {	\n"
"	background-color: rgb(18"
                        "9, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"#bottomMenu .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 20px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#bottomMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#bottomMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"#leftMenuFrame{\n"
"	border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Toggle Button */\n"
"#toggleButton {\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 20px solid transparent;\n"
"	background-color: rgb(37, 41, 48);\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"	color: rgb(113, 126, 149);\n"
"}\n"
"#toggleButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#toggleButton:pressed {\n"
"	background-color: rgb("
                        "189, 147, 249);\n"
"}\n"
"\n"
"/* Title Menu */\n"
"#titleRightInfo { padding-left: 10px; }\n"
"\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Extra Tab */\n"
"#extraLeftBox {	\n"
"	background-color: rgb(44, 49, 58);\n"
"}\n"
"#extraTopBg{	\n"
"	background-color: rgb(189, 147, 249)\n"
"}\n"
"\n"
"/* Icon */\n"
"#extraIcon {\n"
"	background-position: center;\n"
"	background-repeat: no-repeat;\n"
"	background-image: url(:/icons/images/icons/icon_settings.png);\n"
"}\n"
"\n"
"/* Label */\n"
"#extraLabel { color: rgb(255, 255, 255); }\n"
"\n"
"/* Btn Close */\n"
"#extraCloseColumnBtn { background-color: rgba(255, 255, 255, 0); border: none;  border-radius: 5px; }\n"
"#extraCloseColumnBtn:hover { background-color: rgb(196, 161, 249); border-style: solid; border-radius: 4px; }\n"
"#extraCloseColumnBtn:pressed { background-color: rgb(180, 141, 238); border-style: solid; border-radius: 4px; }\n"
"\n"
"/* Extra Content */\n"
"#extraContent{\n"
"	border"
                        "-top: 3px solid rgb(40, 44, 52);\n"
"}\n"
"\n"
"/* Extra Top Menus */\n"
"#extraTopMenu .QPushButton {\n"
"background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#extraTopMenu .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#extraTopMenu .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Content App */\n"
"#contentTopBg{	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"#contentBottom{\n"
"	border-top: 3px solid rgb(44, 49, 58);\n"
"}\n"
"\n"
"/* Top Buttons */\n"
"#rightButtons .QPushButton { background-color: rgba(255, 255, 255, 0); border: none;  border-radius: 5px; }\n"
"#rightButtons .QPushButton:hover { background-color: rgb(44, 49, 57); border-sty"
                        "le: solid; border-radius: 4px; }\n"
"#rightButtons .QPushButton:pressed { background-color: rgb(23, 26, 30); border-style: solid; border-radius: 4px; }\n"
"\n"
"/* Theme Settings */\n"
"#extraRightBox { background-color: rgb(44, 49, 58); }\n"
"#themeSettingsTopDetail { background-color: rgb(189, 147, 249); }\n"
"\n"
"/* Bottom Bar */\n"
"#bottomBar { background-color: rgb(44, 49, 58); }\n"
"#bottomBar QLabel { font-size: 11px; color: rgb(113, 126, 149); padding-left: 10px; padding-right: 10px; padding-bottom: 2px; }\n"
"\n"
"/* CONTENT SETTINGS */\n"
"/* MENUS */\n"
"#contentSettings .QPushButton {	\n"
"	background-position: left center;\n"
"    background-repeat: no-repeat;\n"
"	border: none;\n"
"	border-left: 22px solid transparent;\n"
"	background-color:transparent;\n"
"	text-align: left;\n"
"	padding-left: 44px;\n"
"}\n"
"#contentSettings .QPushButton:hover {\n"
"	background-color: rgb(40, 44, 52);\n"
"}\n"
"#contentSettings .QPushButton:pressed {	\n"
"	background-color: rgb(189, 147, 249);\n"
"	color: rgb"
                        "(255, 255, 255);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"QTableWidget */\n"
"QTableWidget {	\n"
"	background-color: transparent;\n"
"	padding: 10px;\n"
"	border-radius: 5px;\n"
"	gridline-color: rgb(44, 49, 58);\n"
"	border-bottom: 1px solid rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::item{\n"
"	border-color: rgb(44, 49, 60);\n"
"	padding-left: 5px;\n"
"	padding-right: 5px;\n"
"	gridline-color: rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::item:selected{\n"
"	background-color: rgb(189, 147, 249);\n"
"}\n"
"QHeaderView::section{\n"
"	background-color: rgb(33, 37, 43);\n"
"	max-width: 30px;\n"
"	border: 1px solid rgb(44, 49, 58);\n"
"	border-style: none;\n"
"    border-bottom: 1px solid rgb(44, 49, 60);\n"
"    border-right: 1px solid rgb(44, 49, 60);\n"
"}\n"
"QTableWidget::horizontalHeader {	\n"
"	background-color: rgb(33, 37, 43);\n"
"}\n"
"QHeaderView::section:horizontal\n"
"{\n"
"    border: 1px solid rgb(33, 37, 43);\n"
"	background-co"
                        "lor: rgb(33, 37, 43);\n"
"	padding: 3px;\n"
"	border-top-left-radius: 7px;\n"
"    border-top-right-radius: 7px;\n"
"}\n"
"QHeaderView::section:vertical\n"
"{\n"
"    border: 1px solid rgb(44, 49, 60);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"LineEdit */\n"
"QLineEdit {\n"
"	background-color: rgb(33, 37, 43);\n"
"	border-radius: 5px;\n"
"	border: 2px solid rgb(33, 37, 43);\n"
"	padding-left: 10px;\n"
"	selection-color: rgb(255, 255, 255);\n"
"	selection-background-color: rgb(255, 121, 198);\n"
"}\n"
"QLineEdit:hover {\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QLineEdit:focus {\n"
"	border: 2px solid rgb(91, 101, 124);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"PlainTextEdit */\n"
"QPlainTextEdit {\n"
"	background-color: rgb(27, 29, 35);\n"
"	border-radius: 5px;\n"
"	padding: 10px;\n"
"	selection-color: rgb(255, 255, 255);\n"
"	selection-background-c"
                        "olor: rgb(255, 121, 198);\n"
"}\n"
"QPlainTextEdit  QScrollBar:vertical {\n"
"    width: 8px;\n"
" }\n"
"QPlainTextEdit  QScrollBar:horizontal {\n"
"    height: 8px;\n"
" }\n"
"QPlainTextEdit:hover {\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QPlainTextEdit:focus {\n"
"	border: 2px solid rgb(91, 101, 124);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"ScrollBars */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    height: 8px;\n"
"    margin: 0px 21px 0 21px;\n"
"	border-radius: 0px;\n"
"}\n"
"QScrollBar::handle:horizontal {\n"
"    background: rgb(189, 147, 249);\n"
"    min-width: 25px;\n"
"	border-radius: 4px\n"
"}\n"
"QScrollBar::add-line:horizontal {\n"
"    border: none;\n"
"    background: rgb(55, 63, 77);\n"
"    width: 20px;\n"
"	border-top-right-radius: 4px;\n"
"    border-bottom-right-radius: 4px;\n"
"    subcontrol-position: right;\n"
"    subcontrol-origin: margin;\n"
"}\n"
""
                        "QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: rgb(55, 63, 77);\n"
"    width: 20px;\n"
"	border-top-left-radius: 4px;\n"
"    border-bottom-left-radius: 4px;\n"
"    subcontrol-position: left;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::up-arrow:horizontal, QScrollBar::down-arrow:horizontal\n"
"{\n"
"     background: none;\n"
"}\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal\n"
"{\n"
"     background: none;\n"
"}\n"
" QScrollBar:vertical {\n"
"	border: none;\n"
"    background: rgb(52, 59, 72);\n"
"    width: 8px;\n"
"    margin: 21px 0 21px 0;\n"
"	border-radius: 0px;\n"
" }\n"
" QScrollBar::handle:vertical {	\n"
"	background: rgb(189, 147, 249);\n"
"    min-height: 25px;\n"
"	border-radius: 4px\n"
" }\n"
" QScrollBar::add-line:vertical {\n"
"     border: none;\n"
"    background: rgb(55, 63, 77);\n"
"     height: 20px;\n"
"	border-bottom-left-radius: 4px;\n"
"    border-bottom-right-radius: 4px;\n"
"     subcontrol-position: bottom;\n"
"     su"
                        "bcontrol-origin: margin;\n"
" }\n"
" QScrollBar::sub-line:vertical {\n"
"	border: none;\n"
"    background: rgb(55, 63, 77);\n"
"     height: 20px;\n"
"	border-top-left-radius: 4px;\n"
"    border-top-right-radius: 4px;\n"
"     subcontrol-position: top;\n"
"     subcontrol-origin: margin;\n"
" }\n"
" QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {\n"
"     background: none;\n"
" }\n"
"\n"
" QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"     background: none;\n"
" }\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"CheckBox */\n"
"QCheckBox::indicator {\n"
"    border: 3px solid rgb(52, 59, 72);\n"
"	width: 15px;\n"
"	height: 15px;\n"
"	border-radius: 10px;\n"
"    background: rgb(44, 49, 60);\n"
"}\n"
"QCheckBox::indicator:hover {\n"
"    border: 3px solid rgb(58, 66, 81);\n"
"}\n"
"QCheckBox::indicator:checked {\n"
"    background: 3px solid rgb(52, 59, 72);\n"
"	border: 3px solid rgb(52, 59, 72);	\n"
"	back"
                        "ground-image: url(:/icons/images/icons/cil-check-alt.png);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"RadioButton */\n"
"QRadioButton::indicator {\n"
"    border: 3px solid rgb(52, 59, 72);\n"
"	width: 15px;\n"
"	height: 15px;\n"
"	border-radius: 10px;\n"
"    background: rgb(44, 49, 60);\n"
"}\n"
"QRadioButton::indicator:hover {\n"
"    border: 3px solid rgb(58, 66, 81);\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"    background: 3px solid rgb(94, 106, 130);\n"
"	border: 3px solid rgb(52, 59, 72);	\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"ComboBox */\n"
"QComboBox{\n"
"	background-color: rgb(27, 29, 35);\n"
"	border-radius: 5px;\n"
"	border: 2px solid rgb(33, 37, 43);\n"
"	padding: 5px;\n"
"	padding-left: 10px;\n"
"}\n"
"QComboBox:hover{\n"
"	border: 2px solid rgb(64, 71, 88);\n"
"}\n"
"QComboBox::drop-down {\n"
"	subcontrol-origin: padding;\n"
"	subco"
                        "ntrol-position: top right;\n"
"	width: 25px; \n"
"	border-left-width: 3px;\n"
"	border-left-color: rgba(39, 44, 54, 150);\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 3px;\n"
"	border-bottom-right-radius: 3px;	\n"
"	background-image: url(:/icons/images/icons/cil-arrow-bottom.png);\n"
"	background-position: center;\n"
"	background-repeat: no-reperat;\n"
" }\n"
"QComboBox QAbstractItemView {\n"
"	color: rgb(255, 121, 198);	\n"
"	background-color: rgb(33, 37, 43);\n"
"	padding: 10px;\n"
"	selection-background-color: rgb(39, 44, 54);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Sliders */\n"
"QSlider::groove:horizontal {\n"
"    border-radius: 5px;\n"
"    height: 10px;\n"
"	margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::groove:horizontal:hover {\n"
"	background-color: rgb(55, 62, 76);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"    background-color: rgb(189, 147, 249);\n"
"    border: none;\n"
"    h"
                        "eight: 10px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	border-radius: 5px;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}\n"
"QSlider::handle:horizontal:pressed {\n"
"    background-color: rgb(255, 121, 198);\n"
"}\n"
"\n"
"QSlider::groove:vertical {\n"
"    border-radius: 5px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::groove:vertical:hover {\n"
"	background-color: rgb(55, 62, 76);\n"
"}\n"
"QSlider::handle:vertical {\n"
"    background-color: rgb(189, 147, 249);\n"
"	border: none;\n"
"    height: 10px;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"	border-radius: 5px;\n"
"}\n"
"QSlider::handle:vertical:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}\n"
"QSlider::handle:vertical:pressed {\n"
"    background-color: rgb(255, 121, 198);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"CommandLinkButton */\n"
"QCommandLi"
                        "nkButton {	\n"
"	color: rgb(255, 121, 198);\n"
"	border-radius: 5px;\n"
"	padding: 5px;\n"
"	color: rgb(255, 170, 255);\n"
"}\n"
"QCommandLinkButton:hover {	\n"
"	color: rgb(255, 170, 255);\n"
"	background-color: rgb(44, 49, 60);\n"
"}\n"
"QCommandLinkButton:pressed {	\n"
"	color: rgb(189, 147, 249);\n"
"	background-color: rgb(52, 58, 71);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"Button */\n"
"#pagesContainer QPushButton {\n"
"	border: 2px solid rgb(52, 59, 72);\n"
"	border-radius: 5px;	\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"#pagesContainer QPushButton:hover {\n"
"	background-color: rgb(57, 65, 80);\n"
"	border: 2px solid rgb(61, 70, 86);\n"
"}\n"
"#pagesContainer QPushButton:pressed {	\n"
"	background-color: rgb(35, 40, 49);\n"
"	border: 2px solid rgb(43, 50, 61);\n"
"}\n"
"\n"
"/* /////////////////////////////////////////////////////////////////////////////////////////////////\n"
"QListWidget */\n"
"QListWidget {\n"
" "
                        "   background-color: transparent;\n"
"    padding: 5px;\n"
"    border-radius: 5px;\n"
"    border: none;\n"
"    outline: none;\n"
"}\n"
"QListWidget::item {\n"
"    border-color: rgb(44, 49, 60);\n"
"    padding-left: 10px;\n"
"    padding-right: 5px;\n"
"    min-height: 35px; /* \u589e\u52a0\u884c\u9ad8 */\n"
"    border-radius: 4px; /* \u5706\u89d2 */\n"
"    margin: 2px 0; /* \u9879\u4e4b\u95f4\u7684\u95f4\u8ddd */\n"
"}\n"
"QListWidget::item:selected {\n"
"    background-color: rgb(189, 147, 249);\n"
"    color: rgb(255, 255, 255);\n"
"    font-weight: bold;\n"
"}\n"
"QListWidget::item:hover {\n"
"    background-color: rgb(50, 55, 65);\n"
"    border: 1px solid rgb(64, 71, 88);\n"
"}\n"
"QListWidget::item:disabled {\n"
"    color: rgb(80, 80, 80);\n"
"}\n"
"\n"
"")
        self.horizontalLayout_6 = QHBoxLayout(self.styleSheet)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(10, 10, 10, 10)
        self.bgApp = QFrame(self.styleSheet)
        self.bgApp.setObjectName(u"bgApp")
        self.bgApp.setStyleSheet(u"")
        self.bgApp.setFrameShape(QFrame.Shape.NoFrame)
        self.bgApp.setFrameShadow(QFrame.Shadow.Raised)
        self.appLayout = QHBoxLayout(self.bgApp)
        self.appLayout.setSpacing(0)
        self.appLayout.setObjectName(u"appLayout")
        self.appLayout.setContentsMargins(0, 0, 0, 0)
        self.leftMenuBg = QFrame(self.bgApp)
        self.leftMenuBg.setObjectName(u"leftMenuBg")
        self.leftMenuBg.setMinimumSize(QSize(60, 0))
        self.leftMenuBg.setMaximumSize(QSize(60, 16777215))
        self.leftMenuBg.setFrameShape(QFrame.Shape.NoFrame)
        self.leftMenuBg.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.leftMenuBg)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.topLogoInfo = QFrame(self.leftMenuBg)
        self.topLogoInfo.setObjectName(u"topLogoInfo")
        self.topLogoInfo.setMinimumSize(QSize(0, 50))
        self.topLogoInfo.setMaximumSize(QSize(16777215, 50))
        self.topLogoInfo.setFrameShape(QFrame.Shape.NoFrame)
        self.topLogoInfo.setFrameShadow(QFrame.Shadow.Raised)
        self.topLogo = QFrame(self.topLogoInfo)
        self.topLogo.setObjectName(u"topLogo")
        self.topLogo.setGeometry(QRect(10, 5, 42, 42))
        self.topLogo.setMinimumSize(QSize(42, 42))
        self.topLogo.setMaximumSize(QSize(42, 42))
        self.topLogo.setFrameShape(QFrame.Shape.NoFrame)
        self.topLogo.setFrameShadow(QFrame.Shadow.Raised)
        self.titleLeftApp = QLabel(self.topLogoInfo)
        self.titleLeftApp.setObjectName(u"titleLeftApp")
        self.titleLeftApp.setGeometry(QRect(70, 8, 160, 20))
        font1 = QFont()
        font1.setFamilies([u"Segoe UI Semibold"])
        font1.setPointSize(12)
        font1.setBold(False)
        font1.setItalic(False)
        self.titleLeftApp.setFont(font1)
        self.titleLeftApp.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.titleLeftDescription = QLabel(self.topLogoInfo)
        self.titleLeftDescription.setObjectName(u"titleLeftDescription")
        self.titleLeftDescription.setGeometry(QRect(70, 27, 160, 16))
        self.titleLeftDescription.setMaximumSize(QSize(16777215, 16))
        font2 = QFont()
        font2.setFamilies([u"Segoe UI"])
        font2.setPointSize(8)
        font2.setBold(False)
        font2.setItalic(False)
        self.titleLeftDescription.setFont(font2)
        self.titleLeftDescription.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.verticalLayout_3.addWidget(self.topLogoInfo)

        self.leftMenuFrame = QFrame(self.leftMenuBg)
        self.leftMenuFrame.setObjectName(u"leftMenuFrame")
        self.leftMenuFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.leftMenuFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalMenuLayout = QVBoxLayout(self.leftMenuFrame)
        self.verticalMenuLayout.setSpacing(0)
        self.verticalMenuLayout.setObjectName(u"verticalMenuLayout")
        self.verticalMenuLayout.setContentsMargins(0, 0, 0, 0)
        self.toggleBox = QFrame(self.leftMenuFrame)
        self.toggleBox.setObjectName(u"toggleBox")
        self.toggleBox.setMaximumSize(QSize(16777215, 45))
        self.toggleBox.setFrameShape(QFrame.Shape.NoFrame)
        self.toggleBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.toggleBox)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.toggleButton = QPushButton(self.toggleBox)
        self.toggleButton.setObjectName(u"toggleButton")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.toggleButton.sizePolicy().hasHeightForWidth())
        self.toggleButton.setSizePolicy(sizePolicy)
        self.toggleButton.setMinimumSize(QSize(0, 45))
        self.toggleButton.setFont(font)
        self.toggleButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggleButton.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.toggleButton.setStyleSheet(u"background-image: url(:/icons/images/icons/icon_menu.png);")

        self.verticalLayout_4.addWidget(self.toggleButton)


        self.verticalMenuLayout.addWidget(self.toggleBox)

        self.topMenu = QFrame(self.leftMenuFrame)
        self.topMenu.setObjectName(u"topMenu")
        self.topMenu.setFrameShape(QFrame.Shape.NoFrame)
        self.topMenu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.topMenu)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.btn_home = QPushButton(self.topMenu)
        self.btn_home.setObjectName(u"btn_home")
        sizePolicy.setHeightForWidth(self.btn_home.sizePolicy().hasHeightForWidth())
        self.btn_home.setSizePolicy(sizePolicy)
        self.btn_home.setMinimumSize(QSize(0, 45))
        self.btn_home.setFont(font)
        self.btn_home.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_home.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_home.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-home.png);")

        self.verticalLayout_8.addWidget(self.btn_home)

        self.btn_additional_information = QPushButton(self.topMenu)
        self.btn_additional_information.setObjectName(u"btn_additional_information")
        self.btn_additional_information.setMinimumSize(QSize(0, 45))
        self.btn_additional_information.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-laptop.png)")

        self.verticalLayout_8.addWidget(self.btn_additional_information)

        self.btn_save = QPushButton(self.topMenu)
        self.btn_save.setObjectName(u"btn_save")
        sizePolicy.setHeightForWidth(self.btn_save.sizePolicy().hasHeightForWidth())
        self.btn_save.setSizePolicy(sizePolicy)
        self.btn_save.setMinimumSize(QSize(0, 45))
        self.btn_save.setFont(font)
        self.btn_save.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_save.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_save.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-save.png)")

        self.verticalLayout_8.addWidget(self.btn_save)

        self.btn_exit = QPushButton(self.topMenu)
        self.btn_exit.setObjectName(u"btn_exit")
        sizePolicy.setHeightForWidth(self.btn_exit.sizePolicy().hasHeightForWidth())
        self.btn_exit.setSizePolicy(sizePolicy)
        self.btn_exit.setMinimumSize(QSize(0, 45))
        self.btn_exit.setFont(font)
        self.btn_exit.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_exit.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_exit.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-x.png);")

        self.verticalLayout_8.addWidget(self.btn_exit)


        self.verticalMenuLayout.addWidget(self.topMenu, 0, Qt.AlignmentFlag.AlignTop)

        self.bottomMenu = QFrame(self.leftMenuFrame)
        self.bottomMenu.setObjectName(u"bottomMenu")
        self.bottomMenu.setFrameShape(QFrame.Shape.NoFrame)
        self.bottomMenu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.bottomMenu)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.toggleLeftBox = QPushButton(self.bottomMenu)
        self.toggleLeftBox.setObjectName(u"toggleLeftBox")
        sizePolicy.setHeightForWidth(self.toggleLeftBox.sizePolicy().hasHeightForWidth())
        self.toggleLeftBox.setSizePolicy(sizePolicy)
        self.toggleLeftBox.setMinimumSize(QSize(0, 45))
        self.toggleLeftBox.setFont(font)
        self.toggleLeftBox.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.toggleLeftBox.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.toggleLeftBox.setStyleSheet(u"background-image: url(:/icons/images/icons/icon_settings.png);")

        self.verticalLayout_9.addWidget(self.toggleLeftBox)


        self.verticalMenuLayout.addWidget(self.bottomMenu, 0, Qt.AlignmentFlag.AlignBottom)


        self.verticalLayout_3.addWidget(self.leftMenuFrame)


        self.appLayout.addWidget(self.leftMenuBg)

        self.extraLeftBox = QFrame(self.bgApp)
        self.extraLeftBox.setObjectName(u"extraLeftBox")
        self.extraLeftBox.setMinimumSize(QSize(0, 0))
        self.extraLeftBox.setMaximumSize(QSize(0, 16777215))
        self.extraLeftBox.setFrameShape(QFrame.Shape.NoFrame)
        self.extraLeftBox.setFrameShadow(QFrame.Shadow.Raised)
        self.extraColumLayout = QVBoxLayout(self.extraLeftBox)
        self.extraColumLayout.setSpacing(0)
        self.extraColumLayout.setObjectName(u"extraColumLayout")
        self.extraColumLayout.setContentsMargins(0, 0, 0, 0)
        self.extraTopBg = QFrame(self.extraLeftBox)
        self.extraTopBg.setObjectName(u"extraTopBg")
        self.extraTopBg.setMinimumSize(QSize(0, 50))
        self.extraTopBg.setMaximumSize(QSize(16777215, 50))
        self.extraTopBg.setFrameShape(QFrame.Shape.NoFrame)
        self.extraTopBg.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.extraTopBg)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.extraTopLayout = QGridLayout()
        self.extraTopLayout.setObjectName(u"extraTopLayout")
        self.extraTopLayout.setHorizontalSpacing(10)
        self.extraTopLayout.setVerticalSpacing(0)
        self.extraTopLayout.setContentsMargins(10, -1, 10, -1)
        self.extraIcon = QFrame(self.extraTopBg)
        self.extraIcon.setObjectName(u"extraIcon")
        self.extraIcon.setMinimumSize(QSize(20, 0))
        self.extraIcon.setMaximumSize(QSize(20, 20))
        self.extraIcon.setFrameShape(QFrame.Shape.NoFrame)
        self.extraIcon.setFrameShadow(QFrame.Shadow.Raised)

        self.extraTopLayout.addWidget(self.extraIcon, 0, 0, 1, 1)

        self.extraLabel = QLabel(self.extraTopBg)
        self.extraLabel.setObjectName(u"extraLabel")
        self.extraLabel.setMinimumSize(QSize(150, 0))

        self.extraTopLayout.addWidget(self.extraLabel, 0, 1, 1, 1)

        self.extraCloseColumnBtn = QPushButton(self.extraTopBg)
        self.extraCloseColumnBtn.setObjectName(u"extraCloseColumnBtn")
        self.extraCloseColumnBtn.setMinimumSize(QSize(28, 28))
        self.extraCloseColumnBtn.setMaximumSize(QSize(28, 28))
        self.extraCloseColumnBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/icons/images/icons/icon_close.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.extraCloseColumnBtn.setIcon(icon)
        self.extraCloseColumnBtn.setIconSize(QSize(20, 20))

        self.extraTopLayout.addWidget(self.extraCloseColumnBtn, 0, 2, 1, 1)


        self.verticalLayout_5.addLayout(self.extraTopLayout)


        self.extraColumLayout.addWidget(self.extraTopBg)

        self.extraContent = QFrame(self.extraLeftBox)
        self.extraContent.setObjectName(u"extraContent")
        self.extraContent.setFrameShape(QFrame.Shape.NoFrame)
        self.extraContent.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.extraContent)
        self.verticalLayout_12.setSpacing(15)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(15, 15, 15, 15)
        self.frame_font_setting = QFrame(self.extraContent)
        self.frame_font_setting.setObjectName(u"frame_font_setting")
        self.frame_font_setting.setFrameShape(QFrame.Shape.NoFrame)
        self.layout_font_setting = QVBoxLayout(self.frame_font_setting)
        self.layout_font_setting.setSpacing(5)
        self.layout_font_setting.setObjectName(u"layout_font_setting")
        self.layout_font_setting.setContentsMargins(0, 0, 0, 0)
        self.label_font_title = QLabel(self.frame_font_setting)
        self.label_font_title.setObjectName(u"label_font_title")
        self.label_font_title.setStyleSheet(u"color: rgb(189, 147, 249); font-weight: bold; font-size: 11pt;")

        self.layout_font_setting.addWidget(self.label_font_title)

        self.combo_font_family = QComboBox(self.frame_font_setting)
        self.combo_font_family.addItem("")
        self.combo_font_family.addItem("")
        self.combo_font_family.addItem("")
        self.combo_font_family.addItem("")
        self.combo_font_family.setObjectName(u"combo_font_family")
        self.combo_font_family.setStyleSheet(u"QComboBox {\n"
"	background-color: rgb(33, 37, 43);\n"
"	border-radius: 5px;\n"
"	border: 1px solid rgb(64, 71, 88);\n"
"	padding: 5px;\n"
"	color: rgb(221, 221, 221);\n"
"}\n"
"QComboBox:hover { border: 1px solid rgb(91, 101, 124); }\n"
"QComboBox::drop-down {\n"
"	subcontrol-origin: padding;\n"
"	subcontrol-position: top right;\n"
"	width: 25px;\n"
"	border-left-width: 1px;\n"
"	border-left-color: rgba(39, 44, 54, 150);\n"
"	border-left-style: solid;\n"
"	border-top-right-radius: 3px;\n"
"	border-bottom-right-radius: 3px;\n"
"	background-image: url(:/icons/images/icons/cil-arrow-bottom.png);\n"
"	background-position: center;\n"
"	background-repeat: no-repeat;\n"
"}\n"
"QComboBox QAbstractItemView {\n"
"	color: rgb(255, 121, 198);\n"
"	background-color: rgb(33, 37, 43);\n"
"	padding: 5px;\n"
"	selection-background-color: rgb(39, 44, 54);\n"
"}")

        self.layout_font_setting.addWidget(self.combo_font_family)


        self.verticalLayout_12.addWidget(self.frame_font_setting)

        self.frame_line_spacing_setting = QFrame(self.extraContent)
        self.frame_line_spacing_setting.setObjectName(u"frame_line_spacing_setting")
        self.frame_line_spacing_setting.setFrameShape(QFrame.Shape.NoFrame)
        self.layout_line_spacing_setting = QVBoxLayout(self.frame_line_spacing_setting)
        self.layout_line_spacing_setting.setSpacing(5)
        self.layout_line_spacing_setting.setObjectName(u"layout_line_spacing_setting")
        self.layout_line_spacing_setting.setContentsMargins(0, 0, 0, 0)
        self.label_line_title = QLabel(self.frame_line_spacing_setting)
        self.label_line_title.setObjectName(u"label_line_title")
        self.label_line_title.setStyleSheet(u"color: rgb(189, 147, 249); font-weight: bold; font-size: 11pt;")

        self.layout_line_spacing_setting.addWidget(self.label_line_title)

        self.layout_line_slider = QHBoxLayout()
        self.layout_line_slider.setObjectName(u"layout_line_slider")
        self.slider_line_spacing = QSlider(self.frame_line_spacing_setting)
        self.slider_line_spacing.setObjectName(u"slider_line_spacing")
        self.slider_line_spacing.setStyleSheet(u"QSlider::groove:horizontal {\n"
"    border-radius: 5px;\n"
"    height: 8px;\n"
"	margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"    background-color: rgb(189, 147, 249);\n"
"    border: none;\n"
"    height: 16px;\n"
"    width: 16px;\n"
"    margin: -4px 0;\n"
"	border-radius: 8px;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"    background-color: rgb(195, 155, 255);\n"
"}")
        self.slider_line_spacing.setMinimum(20)
        self.slider_line_spacing.setMaximum(400)
        self.slider_line_spacing.setValue(20)
        self.slider_line_spacing.setOrientation(Qt.Orientation.Horizontal)

        self.layout_line_slider.addWidget(self.slider_line_spacing)

        self.label_line_value = QLabel(self.frame_line_spacing_setting)
        self.label_line_value.setObjectName(u"label_line_value")
        self.label_line_value.setMinimumSize(QSize(30, 0))
        self.label_line_value.setStyleSheet(u"color: rgb(255, 121, 198); font-weight: bold;")
        self.label_line_value.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.layout_line_slider.addWidget(self.label_line_value)


        self.layout_line_spacing_setting.addLayout(self.layout_line_slider)


        self.verticalLayout_12.addWidget(self.frame_line_spacing_setting)

        self.frame_font_size_setting = QFrame(self.extraContent)
        self.frame_font_size_setting.setObjectName(u"frame_font_size_setting")
        self.frame_font_size_setting.setFrameShape(QFrame.Shape.NoFrame)
        self.layout_font_size_setting = QVBoxLayout(self.frame_font_size_setting)
        self.layout_font_size_setting.setSpacing(5)
        self.layout_font_size_setting.setObjectName(u"layout_font_size_setting")
        self.layout_font_size_setting.setContentsMargins(0, 0, 0, 0)
        self.label_size_title = QLabel(self.frame_font_size_setting)
        self.label_size_title.setObjectName(u"label_size_title")
        self.label_size_title.setStyleSheet(u"color: rgb(189, 147, 249); font-weight: bold; font-size: 11pt;")

        self.layout_font_size_setting.addWidget(self.label_size_title)

        self.layout_size_slider = QHBoxLayout()
        self.layout_size_slider.setObjectName(u"layout_size_slider")
        self.slider_font_size = QSlider(self.frame_font_size_setting)
        self.slider_font_size.setObjectName(u"slider_font_size")
        self.slider_font_size.setStyleSheet(u"QSlider::groove:horizontal {\n"
"    border-radius: 5px;\n"
"    height: 8px;\n"
"	margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"    background-color: rgb(255, 121, 198);\n"
"    border: none;\n"
"    height: 16px;\n"
"    width: 16px;\n"
"    margin: -4px 0;\n"
"	border-radius: 8px;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"    background-color: rgb(255, 150, 210);\n"
"}")
        self.slider_font_size.setMinimum(12)
        self.slider_font_size.setMaximum(36)
        self.slider_font_size.setValue(14)
        self.slider_font_size.setOrientation(Qt.Orientation.Horizontal)

        self.layout_size_slider.addWidget(self.slider_font_size)

        self.label_size_value = QLabel(self.frame_font_size_setting)
        self.label_size_value.setObjectName(u"label_size_value")
        self.label_size_value.setMinimumSize(QSize(30, 0))
        self.label_size_value.setStyleSheet(u"color: rgb(255, 121, 198); font-weight: bold;")
        self.label_size_value.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.layout_size_slider.addWidget(self.label_size_value)


        self.layout_font_size_setting.addLayout(self.layout_size_slider)


        self.verticalLayout_12.addWidget(self.frame_font_size_setting)

        self.frame_margins_setting = QFrame(self.extraContent)
        self.frame_margins_setting.setObjectName(u"frame_margins_setting")
        self.frame_margins_setting.setFrameShape(QFrame.Shape.NoFrame)
        self.layout_margins_setting = QVBoxLayout(self.frame_margins_setting)
        self.layout_margins_setting.setSpacing(5)
        self.layout_margins_setting.setObjectName(u"layout_margins_setting")
        self.layout_margins_setting.setContentsMargins(0, 0, 0, 0)
        self.label_margin_title = QLabel(self.frame_margins_setting)
        self.label_margin_title.setObjectName(u"label_margin_title")
        self.label_margin_title.setStyleSheet(u"color: rgb(189, 147, 249); font-weight: bold; font-size: 11pt;")

        self.layout_margins_setting.addWidget(self.label_margin_title)

        self.layout_margin_slider = QHBoxLayout()
        self.layout_margin_slider.setObjectName(u"layout_margin_slider")
        self.slider_margins = QSlider(self.frame_margins_setting)
        self.slider_margins.setObjectName(u"slider_margins")
        self.slider_margins.setStyleSheet(u"QSlider::groove:horizontal {\n"
"    border-radius: 5px;\n"
"    height: 8px;\n"
"	margin: 0px;\n"
"	background-color: rgb(52, 59, 72);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"    background-color: rgb(80, 250, 123);\n"
"    border: none;\n"
"    height: 16px;\n"
"    width: 16px;\n"
"    margin: -4px 0;\n"
"	border-radius: 8px;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"    background-color: rgb(100, 255, 140);\n"
"}")
        self.slider_margins.setMinimum(40)
        self.slider_margins.setMaximum(400)
        self.slider_margins.setValue(40)
        self.slider_margins.setOrientation(Qt.Orientation.Horizontal)

        self.layout_margin_slider.addWidget(self.slider_margins)

        self.label_margin_value = QLabel(self.frame_margins_setting)
        self.label_margin_value.setObjectName(u"label_margin_value")
        self.label_margin_value.setMinimumSize(QSize(30, 0))
        self.label_margin_value.setStyleSheet(u"color: rgb(80, 250, 123); font-weight: bold;")
        self.label_margin_value.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.layout_margin_slider.addWidget(self.label_margin_value)


        self.layout_margins_setting.addLayout(self.layout_margin_slider)


        self.verticalLayout_12.addWidget(self.frame_margins_setting)

        self.verticalSpacer_extra_content = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_12.addItem(self.verticalSpacer_extra_content)


        self.extraColumLayout.addWidget(self.extraContent)


        self.appLayout.addWidget(self.extraLeftBox)

        self.contentBox = QFrame(self.bgApp)
        self.contentBox.setObjectName(u"contentBox")
        self.contentBox.setFrameShape(QFrame.Shape.NoFrame)
        self.contentBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.contentBox)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.contentTopBg = QFrame(self.contentBox)
        self.contentTopBg.setObjectName(u"contentTopBg")
        self.contentTopBg.setMinimumSize(QSize(0, 50))
        self.contentTopBg.setMaximumSize(QSize(16777215, 50))
        self.contentTopBg.setFrameShape(QFrame.Shape.NoFrame)
        self.contentTopBg.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.contentTopBg)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 10, 0)
        self.leftBox = QFrame(self.contentTopBg)
        self.leftBox.setObjectName(u"leftBox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.leftBox.sizePolicy().hasHeightForWidth())
        self.leftBox.setSizePolicy(sizePolicy1)
        self.leftBox.setFrameShape(QFrame.Shape.NoFrame)
        self.leftBox.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.leftBox)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.titleRightInfo = QLabel(self.leftBox)
        self.titleRightInfo.setObjectName(u"titleRightInfo")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.titleRightInfo.sizePolicy().hasHeightForWidth())
        self.titleRightInfo.setSizePolicy(sizePolicy2)
        self.titleRightInfo.setMaximumSize(QSize(16777215, 45))
        self.titleRightInfo.setFont(font)
        self.titleRightInfo.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.titleRightInfo)


        self.horizontalLayout.addWidget(self.leftBox)

        self.rightButtons = QFrame(self.contentTopBg)
        self.rightButtons.setObjectName(u"rightButtons")
        self.rightButtons.setMinimumSize(QSize(0, 28))
        self.rightButtons.setFrameShape(QFrame.Shape.NoFrame)
        self.rightButtons.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.rightButtons)
        self.horizontalLayout_2.setSpacing(5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.settingsTopBtn = QPushButton(self.rightButtons)
        self.settingsTopBtn.setObjectName(u"settingsTopBtn")
        self.settingsTopBtn.setMinimumSize(QSize(28, 28))
        self.settingsTopBtn.setMaximumSize(QSize(28, 28))
        self.settingsTopBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u":/icons/images/icons/icon_settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.settingsTopBtn.setIcon(icon1)
        self.settingsTopBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.settingsTopBtn)

        self.minimizeAppBtn = QPushButton(self.rightButtons)
        self.minimizeAppBtn.setObjectName(u"minimizeAppBtn")
        self.minimizeAppBtn.setMinimumSize(QSize(28, 28))
        self.minimizeAppBtn.setMaximumSize(QSize(28, 28))
        self.minimizeAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon2 = QIcon()
        icon2.addFile(u":/icons/images/icons/icon_minimize.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.minimizeAppBtn.setIcon(icon2)
        self.minimizeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.minimizeAppBtn)

        self.maximizeRestoreAppBtn = QPushButton(self.rightButtons)
        self.maximizeRestoreAppBtn.setObjectName(u"maximizeRestoreAppBtn")
        self.maximizeRestoreAppBtn.setMinimumSize(QSize(28, 28))
        self.maximizeRestoreAppBtn.setMaximumSize(QSize(28, 28))
        font3 = QFont()
        font3.setFamilies([u"Segoe UI"])
        font3.setPointSize(10)
        font3.setBold(False)
        font3.setItalic(False)
        font3.setStyleStrategy(QFont.PreferDefault)
        self.maximizeRestoreAppBtn.setFont(font3)
        self.maximizeRestoreAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon3 = QIcon()
        icon3.addFile(u":/icons/images/icons/icon_maximize.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.maximizeRestoreAppBtn.setIcon(icon3)
        self.maximizeRestoreAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.maximizeRestoreAppBtn)

        self.closeAppBtn = QPushButton(self.rightButtons)
        self.closeAppBtn.setObjectName(u"closeAppBtn")
        self.closeAppBtn.setMinimumSize(QSize(28, 28))
        self.closeAppBtn.setMaximumSize(QSize(28, 28))
        self.closeAppBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.closeAppBtn.setIcon(icon)
        self.closeAppBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.closeAppBtn)


        self.horizontalLayout.addWidget(self.rightButtons, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_2.addWidget(self.contentTopBg)

        self.contentBottom = QFrame(self.contentBox)
        self.contentBottom.setObjectName(u"contentBottom")
        self.contentBottom.setFrameShape(QFrame.Shape.NoFrame)
        self.contentBottom.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.contentBottom)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.content = QFrame(self.contentBottom)
        self.content.setObjectName(u"content")
        self.content.setFrameShape(QFrame.Shape.NoFrame)
        self.content.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.content)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.pagesContainer = QFrame(self.content)
        self.pagesContainer.setObjectName(u"pagesContainer")
        self.pagesContainer.setStyleSheet(u"")
        self.pagesContainer.setFrameShape(QFrame.Shape.NoFrame)
        self.pagesContainer.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_15 = QVBoxLayout(self.pagesContainer)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(10, 10, 10, 10)
        self.stackedWidget = QStackedWidget(self.pagesContainer)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"background: transparent;")
        self.home = QWidget()
        self.home.setObjectName(u"home")
        self.verticalLayout_21 = QVBoxLayout(self.home)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.scrollArea_2 = QScrollArea(self.home)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 72, 18))
        self.scrollAreaWidgetContents_2.setMaximumSize(QSize(16777215, 16777215))
        self.horizontalLayout_8 = QHBoxLayout(self.scrollAreaWidgetContents_2)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_21.addWidget(self.scrollArea_2)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, -1)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer)

        self.pushButton_2 = QPushButton(self.home)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(40, 150))
        self.pushButton_2.setMaximumSize(QSize(16777215, 16777215))
        self.pushButton_2.setStyleSheet(u"")

        self.horizontalLayout_7.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.home)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setMinimumSize(QSize(0, 150))

        self.horizontalLayout_7.addWidget(self.pushButton_3)

        self.pushButton_4 = QPushButton(self.home)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setMinimumSize(QSize(0, 150))

        self.horizontalLayout_7.addWidget(self.pushButton_4)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_2)

        self.horizontalLayout_7.setStretch(0, 3)
        self.horizontalLayout_7.setStretch(1, 1)
        self.horizontalLayout_7.setStretch(2, 1)
        self.horizontalLayout_7.setStretch(3, 1)
        self.horizontalLayout_7.setStretch(4, 3)

        self.verticalLayout_21.addLayout(self.horizontalLayout_7)

        self.stackedWidget.addWidget(self.home)
        self.novel_work = QWidget()
        self.novel_work.setObjectName(u"novel_work")
        self.novel_work.setStyleSheet(u"")
        self.verticalLayout_novel = QVBoxLayout(self.novel_work)
        self.verticalLayout_novel.setSpacing(0)
        self.verticalLayout_novel.setObjectName(u"verticalLayout_novel")
        self.verticalLayout_novel.setContentsMargins(0, 0, 0, 0)
        self.novel_top_menu = QFrame(self.novel_work)
        self.novel_top_menu.setObjectName(u"novel_top_menu")
        self.novel_top_menu.setMinimumSize(QSize(0, 50))
        self.novel_top_menu.setMaximumSize(QSize(16777215, 50))
        self.novel_top_menu.setStyleSheet(u"background-color: rgb(33, 37, 43); border-bottom: 1px solid rgb(44, 49, 58);")
        self.novel_top_menu.setFrameShape(QFrame.Shape.NoFrame)
        self.novel_top_menu.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_novel_menu = QHBoxLayout(self.novel_top_menu)
        self.horizontalLayout_novel_menu.setSpacing(10)
        self.horizontalLayout_novel_menu.setObjectName(u"horizontalLayout_novel_menu")
        self.horizontalLayout_novel_menu.setContentsMargins(10, 5, 10, 5)
        self.btn_novel_config = QPushButton(self.novel_top_menu)
        self.btn_novel_config.setObjectName(u"btn_novel_config")
        self.btn_novel_config.setMinimumSize(QSize(80, 35))
        self.btn_novel_config.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")

        self.horizontalLayout_novel_menu.addWidget(self.btn_novel_config)

        self.btn_novel_outline = QPushButton(self.novel_top_menu)
        self.btn_novel_outline.setObjectName(u"btn_novel_outline")
        self.btn_novel_outline.setMinimumSize(QSize(80, 35))
        self.btn_novel_outline.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_novel_outline.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")
        icon4 = QIcon()
        icon4.addFile(u":/icons/images/icons/cil-file.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_novel_outline.setIcon(icon4)

        self.horizontalLayout_novel_menu.addWidget(self.btn_novel_outline)

        self.btn_roles = QPushButton(self.novel_top_menu)
        self.btn_roles.setObjectName(u"btn_roles")
        self.btn_roles.setMinimumSize(QSize(80, 35))
        self.btn_roles.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_roles.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")
        icon5 = QIcon()
        icon5.addFile(u":/icons/images/icons/cil-user.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_roles.setIcon(icon5)

        self.horizontalLayout_novel_menu.addWidget(self.btn_roles)

        self.btn_promp = QPushButton(self.novel_top_menu)
        self.btn_promp.setObjectName(u"btn_promp")
        self.btn_promp.setMinimumSize(QSize(80, 35))
        self.btn_promp.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_promp.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")

        self.horizontalLayout_novel_menu.addWidget(self.btn_promp)

        self.btn_ai = QPushButton(self.novel_top_menu)
        self.btn_ai.setObjectName(u"btn_ai")
        self.btn_ai.setMinimumSize(QSize(80, 35))
        self.btn_ai.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_ai.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")
        icon6 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.NetworkWired))
        self.btn_ai.setIcon(icon6)

        self.horizontalLayout_novel_menu.addWidget(self.btn_ai)

        self.btn_ai_show = QPushButton(self.novel_top_menu)
        self.btn_ai_show.setObjectName(u"btn_ai_show")
        self.btn_ai_show.setMinimumSize(QSize(80, 35))
        self.btn_ai_show.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")

        self.horizontalLayout_novel_menu.addWidget(self.btn_ai_show)

        self.btn_chapter = QPushButton(self.novel_top_menu)
        self.btn_chapter.setObjectName(u"btn_chapter")
        self.btn_chapter.setMinimumSize(QSize(80, 35))
        self.btn_chapter.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_chapter.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")
        icon7 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.DocumentOpen))
        self.btn_chapter.setIcon(icon7)

        self.horizontalLayout_novel_menu.addWidget(self.btn_chapter)

        self.btn_stop = QPushButton(self.novel_top_menu)
        self.btn_stop.setObjectName(u"btn_stop")
        self.btn_stop.setMinimumSize(QSize(80, 35))
        self.btn_stop.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_stop.setStyleSheet(u"QPushButton { background-color: #ff5555; color: white; border: 1px solid #555; }")

        self.horizontalLayout_novel_menu.addWidget(self.btn_stop)

        self.horizontalSpacer_novel_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_novel_menu.addItem(self.horizontalSpacer_novel_2)

        self.btn_novel_close = QPushButton(self.novel_top_menu)
        self.btn_novel_close.setObjectName(u"btn_novel_close")
        self.btn_novel_close.setMinimumSize(QSize(100, 35))
        self.btn_novel_close.setFont(font)
        self.btn_novel_close.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_novel_close.setStyleSheet(u"QPushButton { background-color: rgb(255, 85, 85); color: white; border-radius: 5px; } QPushButton:hover { background-color: rgb(255, 100, 100); }")
        icon8 = QIcon()
        icon8.addFile(u":/icons/images/icons/cil-x.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_novel_close.setIcon(icon8)

        self.horizontalLayout_novel_menu.addWidget(self.btn_novel_close)


        self.verticalLayout_novel.addWidget(self.novel_top_menu)

        self.novel_content_frame = QFrame(self.novel_work)
        self.novel_content_frame.setObjectName(u"novel_content_frame")
        self.novel_content_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.novel_content_frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_novel_body = QHBoxLayout(self.novel_content_frame)
        self.horizontalLayout_novel_body.setSpacing(10)
        self.horizontalLayout_novel_body.setObjectName(u"horizontalLayout_novel_body")
        self.horizontalLayout_novel_body.setContentsMargins(10, 10, 10, 10)
        self.novel_chapter_list_frame = QFrame(self.novel_content_frame)
        self.novel_chapter_list_frame.setObjectName(u"novel_chapter_list_frame")
        self.novel_chapter_list_frame.setMinimumSize(QSize(220, 0))
        self.novel_chapter_list_frame.setMaximumSize(QSize(200, 16777215))
        self.novel_chapter_list_frame.setStyleSheet(u"background-color: rgb(44, 49, 58); border-radius: 5px;")
        self.novel_chapter_list_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.verticalLayout_chapter_list = QVBoxLayout(self.novel_chapter_list_frame)
        self.verticalLayout_chapter_list.setObjectName(u"verticalLayout_chapter_list")
        self.label_chapter_title = QLabel(self.novel_chapter_list_frame)
        self.label_chapter_title.setObjectName(u"label_chapter_title")
        self.label_chapter_title.setStyleSheet(u"font-weight: bold; color: rgb(255, 121, 198); padding: 5px; font-size: 12pt;")
        self.label_chapter_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_chapter_list.addWidget(self.label_chapter_title)

        self.listWidget_chapters = QListWidget(self.novel_chapter_list_frame)
        self.listWidget_chapters.setObjectName(u"listWidget_chapters")
        self.listWidget_chapters.setStyleSheet(u"background-color: transparent;\n"
"border: none;\n"
"color: rgb(221, 221, 221);\n"
"outline: none;\n"
"padding: 2px;")
        self.listWidget_chapters.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.listWidget_chapters.setUniformItemSizes(True)

        self.verticalLayout_chapter_list.addWidget(self.listWidget_chapters)

        self.horizontalLayout_chapter_buttons = QHBoxLayout()
        self.horizontalLayout_chapter_buttons.setSpacing(5)
        self.horizontalLayout_chapter_buttons.setObjectName(u"horizontalLayout_chapter_buttons")
        self.add_chapter = QPushButton(self.novel_chapter_list_frame)
        self.add_chapter.setObjectName(u"add_chapter")
        self.add_chapter.setMinimumSize(QSize(0, 35))
        self.add_chapter.setMaximumSize(QSize(70, 16777215))
        self.add_chapter.setStyleSheet(u"\n"
"                                      QPushButton {\n"
"                                          background-color: rgb(80, 250, 123);\n"
"                                          color: rgb(40, 44, 52);\n"
"                                          border: none;\n"
"                                          border-radius: 4px;\n"
"                                          padding: 5px;\n"
"                                      }\n"
"                                      QPushButton:hover {\n"
"                                          background-color: rgb(100, 255, 140);\n"
"                                      }\n"
"                                      QPushButton:pressed {\n"
"                                          background-color: rgb(60, 200, 100);\n"
"                                      }\n"
"                                  ")

        self.horizontalLayout_chapter_buttons.addWidget(self.add_chapter)

        self.delete_chapter = QPushButton(self.novel_chapter_list_frame)
        self.delete_chapter.setObjectName(u"delete_chapter")
        self.delete_chapter.setMinimumSize(QSize(0, 35))
        self.delete_chapter.setMaximumSize(QSize(70, 16777215))
        self.delete_chapter.setStyleSheet(u"\n"
"                                      QPushButton {\n"
"                                          background-color: rgb(255, 85, 85);\n"
"                                          color: white;\n"
"                                          border: none;\n"
"                                          border-radius: 4px;\n"
"                                          padding: 5px;\n"
"                                      }\n"
"                                      QPushButton:hover {\n"
"                                          background-color: rgb(255, 100, 100);\n"
"                                      }\n"
"                                      QPushButton:pressed {\n"
"                                          background-color: rgb(200, 50, 50);\n"
"                                      }\n"
"                                  ")

        self.horizontalLayout_chapter_buttons.addWidget(self.delete_chapter)


        self.verticalLayout_chapter_list.addLayout(self.horizontalLayout_chapter_buttons)


        self.horizontalLayout_novel_body.addWidget(self.novel_chapter_list_frame)

        self.novel_editor_frame = QFrame(self.novel_content_frame)
        self.novel_editor_frame.setObjectName(u"novel_editor_frame")
        self.novel_editor_frame.setStyleSheet(u"background-color: rgb(27, 29, 35); border-radius: 5px;")
        self.novel_editor_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.verticalLayout_editor = QVBoxLayout(self.novel_editor_frame)
        self.verticalLayout_editor.setSpacing(0)
        self.verticalLayout_editor.setObjectName(u"verticalLayout_editor")
        self.verticalLayout_editor.setContentsMargins(0, 0, 0, 0)
        self.plainTextEdit_novel_content = QTextEdit(self.novel_editor_frame)
        self.plainTextEdit_novel_content.setObjectName(u"plainTextEdit_novel_content")
        font4 = QFont()
        font4.setFamilies([u"JetBrains Mono"])
        font4.setBold(False)
        font4.setItalic(False)
        self.plainTextEdit_novel_content.setFont(font4)
        self.plainTextEdit_novel_content.setStyleSheet(u"QTextEdit {\n"
"    background-color: #1b1d23;\n"
"    color: #f8f8f2;\n"
"    border: 1px solid #44475a;\n"
"    border-radius: 6px;\n"
"    padding: 12px;\n"
"    font-family: \"JetBrains Mono\", \"Consolas\", monospace;\n"
"    font-size: 14px;\n"
"    selection-background-color: #44475a;\n"
"    selection-color: #f8f8f2;\n"
"}\n"
"QTextEdit:focus {\n"
"    border: 1px solid #6272a4;\n"
"}\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #282a36;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"QScrollBar::handle:vertical {\n"
"    background: #44475a;\n"
"    min-height: 20px;\n"
"    border-radius: 6px;\n"
"}\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #6272a4;\n"
"}\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    height: 0px;\n"
"    width: 0px;\n"
"}\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}")

        self.verticalLayout_editor.addWidget(self.plainTextEdit_novel_content)


        self.horizontalLayout_novel_body.addWidget(self.novel_editor_frame)

        self.ai_chat_frame = QFrame(self.novel_content_frame)
        self.ai_chat_frame.setObjectName(u"ai_chat_frame")
        self.ai_chat_frame.setMinimumSize(QSize(0, 0))
        self.ai_chat_frame.setMaximumSize(QSize(0, 16777215))
        self.ai_chat_frame.setStyleSheet(u"background-color: rgb(44, 49, 58); border-radius: 5px; border-left: 1px solid rgb(64, 71, 88);")
        self.ai_chat_frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.verticalLayout_ai_chat = QVBoxLayout(self.ai_chat_frame)
        self.verticalLayout_ai_chat.setSpacing(10)
        self.verticalLayout_ai_chat.setObjectName(u"verticalLayout_ai_chat")
        self.verticalLayout_ai_chat.setContentsMargins(10, 10, 10, 10)
        self.scrollArea_ai_config = QScrollArea(self.ai_chat_frame)
        self.scrollArea_ai_config.setObjectName(u"scrollArea_ai_config")
        self.scrollArea_ai_config.setStyleSheet(u"QScrollArea { background-color: transparent; border: none; } QWidget { background-color: transparent; }")
        self.scrollArea_ai_config.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 253, 424))
        self.verticalLayout_ai_config_content = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_ai_config_content.setSpacing(8)
        self.verticalLayout_ai_config_content.setObjectName(u"verticalLayout_ai_config_content")
        self.verticalLayout_ai_config_content.setContentsMargins(5, 5, 5, 5)
        self.frame_core_roles = QFrame(self.scrollAreaWidgetContents)
        self.frame_core_roles.setObjectName(u"frame_core_roles")
        self.frame_core_roles.setStyleSheet(u"background-color: rgb(33, 37, 43); border-radius: 4px; border: 1px solid rgb(44, 49, 58);")
        self.frame_core_roles.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_core_roles.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_core_roles = QVBoxLayout(self.frame_core_roles)
        self.verticalLayout_core_roles.setSpacing(4)
        self.verticalLayout_core_roles.setObjectName(u"verticalLayout_core_roles")
        self.verticalLayout_core_roles.setContentsMargins(4, 4, 4, 4)
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setSpacing(5)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(5, 5, 5, 5)
        self.btn_select_chapters = QPushButton(self.frame_core_roles)
        self.btn_select_chapters.setObjectName(u"btn_select_chapters")
        self.btn_select_chapters.setMinimumSize(QSize(0, 26))
        self.btn_select_chapters.setMaximumSize(QSize(92, 16777215))
        self.btn_select_chapters.setStyleSheet(u"QPushButton { background-color: rgb(64, 71, 88); color: white; border-radius: 4px; border: 1px solid rgb(91, 101, 124); } QPushButton:hover { background-color: rgb(75, 83, 100); }")

        self.horizontalLayout_9.addWidget(self.btn_select_chapters)

        self.btn_ai_save = QPushButton(self.frame_core_roles)
        self.btn_ai_save.setObjectName(u"btn_ai_save")
        self.btn_ai_save.setMinimumSize(QSize(0, 26))
        self.btn_ai_save.setMaximumSize(QSize(92, 16777215))
        self.btn_ai_save.setStyleSheet(u"QPushButton { background-color: #3c3f4a; color: white; border: 1px solid #555; }")

        self.horizontalLayout_9.addWidget(self.btn_ai_save)

        self.btn_ai_clear = QPushButton(self.frame_core_roles)
        self.btn_ai_clear.setObjectName(u"btn_ai_clear")
        self.btn_ai_clear.setMinimumSize(QSize(0, 25))
        self.btn_ai_clear.setMaximumSize(QSize(90, 16777215))
        self.btn_ai_clear.setStyleSheet(u"QPushButton { background-color: rgb(64, 71, 88); color: white; border-radius: 4px; border: 1px solid rgb(91, 101, 124); } QPushButton:hover { background-color: rgb(75, 83, 100); }")

        self.horizontalLayout_9.addWidget(self.btn_ai_clear)


        self.verticalLayout_core_roles.addLayout(self.horizontalLayout_9)

        self.label_core_roles_title = QLabel(self.frame_core_roles)
        self.label_core_roles_title.setObjectName(u"label_core_roles_title")
        self.label_core_roles_title.setMaximumSize(QSize(16777215, 30))
        self.label_core_roles_title.setStyleSheet(u"color: rgb(255, 121, 198); font-weight: bold; font-size: 11pt;")

        self.verticalLayout_core_roles.addWidget(self.label_core_roles_title)

        self.checkBox_core_1 = QCheckBox(self.frame_core_roles)
        self.checkBox_core_1.setObjectName(u"checkBox_core_1")

        self.verticalLayout_core_roles.addWidget(self.checkBox_core_1)

        self.checkBox_core_2 = QCheckBox(self.frame_core_roles)
        self.checkBox_core_2.setObjectName(u"checkBox_core_2")

        self.verticalLayout_core_roles.addWidget(self.checkBox_core_2)


        self.verticalLayout_ai_config_content.addWidget(self.frame_core_roles)

        self.frame_extra_roles = QFrame(self.scrollAreaWidgetContents)
        self.frame_extra_roles.setObjectName(u"frame_extra_roles")
        self.frame_extra_roles.setStyleSheet(u"background-color: rgb(33, 37, 43); border-radius: 4px; border: 1px solid rgb(44, 49, 58);")
        self.frame_extra_roles.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_extra_roles.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_extra_roles = QVBoxLayout(self.frame_extra_roles)
        self.verticalLayout_extra_roles.setSpacing(4)
        self.verticalLayout_extra_roles.setObjectName(u"verticalLayout_extra_roles")
        self.verticalLayout_extra_roles.setContentsMargins(4, 4, 4, 4)
        self.label_extra_roles_title = QLabel(self.frame_extra_roles)
        self.label_extra_roles_title.setObjectName(u"label_extra_roles_title")
        self.label_extra_roles_title.setMaximumSize(QSize(16777215, 30))
        self.label_extra_roles_title.setStyleSheet(u"color: rgb(189, 147, 249); font-weight: bold; font-size: 11pt;")

        self.verticalLayout_extra_roles.addWidget(self.label_extra_roles_title)

        self.checkBox_extra_1 = QCheckBox(self.frame_extra_roles)
        self.checkBox_extra_1.setObjectName(u"checkBox_extra_1")

        self.verticalLayout_extra_roles.addWidget(self.checkBox_extra_1)

        self.checkBox_extra_2 = QCheckBox(self.frame_extra_roles)
        self.checkBox_extra_2.setObjectName(u"checkBox_extra_2")

        self.verticalLayout_extra_roles.addWidget(self.checkBox_extra_2)


        self.verticalLayout_ai_config_content.addWidget(self.frame_extra_roles)

        self.plainTextEdit_ai_guidance = QPlainTextEdit(self.scrollAreaWidgetContents)
        self.plainTextEdit_ai_guidance.setObjectName(u"plainTextEdit_ai_guidance")
        self.plainTextEdit_ai_guidance.setMinimumSize(QSize(0, 100))
        self.plainTextEdit_ai_guidance.setMaximumSize(QSize(16777215, 150))
        self.plainTextEdit_ai_guidance.setStyleSheet(u"QPlainTextEdit { background-color: rgb(27, 29, 35); border-radius: 4px; border: 1px solid rgb(64, 71, 88); color: rgb(221, 221, 221); padding: 5px; } QPlainTextEdit:focus { border: 1px solid rgb(91, 101, 124); }")

        self.verticalLayout_ai_config_content.addWidget(self.plainTextEdit_ai_guidance)

        self.scrollArea_ai_config.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_ai_chat.addWidget(self.scrollArea_ai_config)

        self.frame_ai_input = QFrame(self.ai_chat_frame)
        self.frame_ai_input.setObjectName(u"frame_ai_input")
        self.frame_ai_input.setFrameShape(QFrame.Shape.NoFrame)
        self.verticalLayout_ai_input = QVBoxLayout(self.frame_ai_input)
        self.verticalLayout_ai_input.setSpacing(5)
        self.verticalLayout_ai_input.setObjectName(u"verticalLayout_ai_input")
        self.verticalLayout_ai_input.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_ai_template = QHBoxLayout()
        self.horizontalLayout_ai_template.setObjectName(u"horizontalLayout_ai_template")
        self.comboBox_ai_templates = QComboBox(self.frame_ai_input)
        self.comboBox_ai_templates.setObjectName(u"comboBox_ai_templates")
        self.comboBox_ai_templates.setStyleSheet(u"background-color: rgb(33, 37, 43); border-radius: 4px; border: 1px solid rgb(64, 71, 88); padding: 4px;")

        self.horizontalLayout_ai_template.addWidget(self.comboBox_ai_templates)

        self.btn_use_temp = QPushButton(self.frame_ai_input)
        self.btn_use_temp.setObjectName(u"btn_use_temp")
        self.btn_use_temp.setMinimumSize(QSize(60, 0))
        self.btn_use_temp.setStyleSheet(u"QPushButton { background-color: rgb(98, 114, 164); color: white; border-radius: 4px; padding: 4px; } QPushButton:hover { background-color: rgb(110, 125, 180); }")

        self.horizontalLayout_ai_template.addWidget(self.btn_use_temp)

        self.btn_preview_temp = QPushButton(self.frame_ai_input)
        self.btn_preview_temp.setObjectName(u"btn_preview_temp")

        self.horizontalLayout_ai_template.addWidget(self.btn_preview_temp)


        self.verticalLayout_ai_input.addLayout(self.horizontalLayout_ai_template)

        self.horizontalLayout_ai_send = QHBoxLayout()
        self.horizontalLayout_ai_send.setObjectName(u"horizontalLayout_ai_send")
        self.lineEdit_ai_input = QLineEdit(self.frame_ai_input)
        self.lineEdit_ai_input.setObjectName(u"lineEdit_ai_input")
        self.lineEdit_ai_input.setStyleSheet(u"background-color: rgb(33, 37, 43); border-radius: 4px; border: 1px solid rgb(64, 71, 88); padding: 6px;")

        self.horizontalLayout_ai_send.addWidget(self.lineEdit_ai_input)

        self.pushButton_ai_send = QPushButton(self.frame_ai_input)
        self.pushButton_ai_send.setObjectName(u"pushButton_ai_send")
        self.pushButton_ai_send.setMinimumSize(QSize(40, 0))
        self.pushButton_ai_send.setStyleSheet(u"QPushButton { background-color: rgb(80, 250, 123); color: rgb(40, 44, 52); border-radius: 4px; font-weight: bold; padding: 4px; } QPushButton:hover { background-color: rgb(100, 255, 140); }")
        icon9 = QIcon()
        icon9.addFile(u":/icons/images/icons/cil-paper-plane.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_ai_send.setIcon(icon9)

        self.horizontalLayout_ai_send.addWidget(self.pushButton_ai_send)


        self.verticalLayout_ai_input.addLayout(self.horizontalLayout_ai_send)


        self.verticalLayout_ai_chat.addWidget(self.frame_ai_input)


        self.horizontalLayout_novel_body.addWidget(self.ai_chat_frame)


        self.verticalLayout_novel.addWidget(self.novel_content_frame)

        self.stackedWidget.addWidget(self.novel_work)
        self.additional_information = QWidget()
        self.additional_information.setObjectName(u"additional_information")
        self.horizontalLayout_10 = QHBoxLayout(self.additional_information)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.novel_chapter_list_frame_2 = QFrame(self.additional_information)
        self.novel_chapter_list_frame_2.setObjectName(u"novel_chapter_list_frame_2")
        self.novel_chapter_list_frame_2.setMinimumSize(QSize(200, 0))
        self.novel_chapter_list_frame_2.setMaximumSize(QSize(200, 16777215))
        self.novel_chapter_list_frame_2.setStyleSheet(u"background-color: rgb(44, 49, 58); border-radius: 5px;")
        self.novel_chapter_list_frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.verticalLayout_chapter_list_2 = QVBoxLayout(self.novel_chapter_list_frame_2)
        self.verticalLayout_chapter_list_2.setObjectName(u"verticalLayout_chapter_list_2")
        self.label_chapter_title_2 = QLabel(self.novel_chapter_list_frame_2)
        self.label_chapter_title_2.setObjectName(u"label_chapter_title_2")
        self.label_chapter_title_2.setStyleSheet(u"font-weight: bold; color: rgb(255, 121, 198); padding: 5px; font-size: 12pt;")
        self.label_chapter_title_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_chapter_list_2.addWidget(self.label_chapter_title_2)

        self.list_additional = QListWidget(self.novel_chapter_list_frame_2)
        self.list_additional.setObjectName(u"list_additional")
        self.list_additional.setStyleSheet(u"background-color: transparent;\n"
"border: none;\n"
"color: rgb(221, 221, 221);\n"
"outline: none;\n"
"padding: 2px;")
        self.list_additional.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.list_additional.setUniformItemSizes(True)

        self.verticalLayout_chapter_list_2.addWidget(self.list_additional)

        self.horizontalLayout_chapter_buttons_2 = QHBoxLayout()
        self.horizontalLayout_chapter_buttons_2.setSpacing(5)
        self.horizontalLayout_chapter_buttons_2.setObjectName(u"horizontalLayout_chapter_buttons_2")
        self.add_additional = QPushButton(self.novel_chapter_list_frame_2)
        self.add_additional.setObjectName(u"add_additional")
        self.add_additional.setMinimumSize(QSize(0, 35))
        self.add_additional.setStyleSheet(u"\n"
"                                      QPushButton {\n"
"                                          background-color: rgb(80, 250, 123);\n"
"                                          color: rgb(40, 44, 52);\n"
"                                          border: none;\n"
"                                          border-radius: 4px;\n"
"                                          padding: 5px;\n"
"                                      }\n"
"                                      QPushButton:hover {\n"
"                                          background-color: rgb(100, 255, 140);\n"
"                                      }\n"
"                                      QPushButton:pressed {\n"
"                                          background-color: rgb(60, 200, 100);\n"
"                                      }\n"
"                                  ")

        self.horizontalLayout_chapter_buttons_2.addWidget(self.add_additional)

        self.delete_additional = QPushButton(self.novel_chapter_list_frame_2)
        self.delete_additional.setObjectName(u"delete_additional")
        self.delete_additional.setMinimumSize(QSize(0, 35))
        self.delete_additional.setStyleSheet(u"\n"
"                                      QPushButton {\n"
"                                          background-color: rgb(255, 85, 85);\n"
"                                          color: white;\n"
"                                          border: none;\n"
"                                          border-radius: 4px;\n"
"                                          padding: 5px;\n"
"                                      }\n"
"                                      QPushButton:hover {\n"
"                                          background-color: rgb(255, 100, 100);\n"
"                                      }\n"
"                                      QPushButton:pressed {\n"
"                                          background-color: rgb(200, 50, 50);\n"
"                                      }\n"
"                                  ")

        self.horizontalLayout_chapter_buttons_2.addWidget(self.delete_additional)


        self.verticalLayout_chapter_list_2.addLayout(self.horizontalLayout_chapter_buttons_2)


        self.horizontalLayout_10.addWidget(self.novel_chapter_list_frame_2)

        self.add_info_text = QTextEdit(self.additional_information)
        self.add_info_text.setObjectName(u"add_info_text")
        self.add_info_text.setFont(font4)
        self.add_info_text.setStyleSheet(u"QTextEdit {\n"
"    background-color: #1b1d23;\n"
"    color: #f8f8f2;\n"
"    border: 1px solid #44475a;\n"
"    border-radius: 6px;\n"
"    padding: 12px;\n"
"    font-family: \"JetBrains Mono\", \"Consolas\", monospace;\n"
"    font-size: 14px;\n"
"    selection-background-color: #44475a;\n"
"    selection-color: #f8f8f2;\n"
"}\n"
"QTextEdit:focus {\n"
"    border: 1px solid #6272a4;\n"
"}\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #282a36;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"QScrollBar::handle:vertical {\n"
"    background: #44475a;\n"
"    min-height: 20px;\n"
"    border-radius: 6px;\n"
"}\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #6272a4;\n"
"}\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    height: 0px;\n"
"    width: 0px;\n"
"}\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}")

        self.horizontalLayout_10.addWidget(self.add_info_text)

        self.stackedWidget.addWidget(self.additional_information)

        self.verticalLayout_15.addWidget(self.stackedWidget)


        self.horizontalLayout_4.addWidget(self.pagesContainer)

        self.extraRightBox = QFrame(self.content)
        self.extraRightBox.setObjectName(u"extraRightBox")
        self.extraRightBox.setMinimumSize(QSize(0, 0))
        self.extraRightBox.setMaximumSize(QSize(0, 16777215))
        self.extraRightBox.setFrameShape(QFrame.Shape.NoFrame)
        self.extraRightBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.extraRightBox)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.themeSettingsTopDetail = QFrame(self.extraRightBox)
        self.themeSettingsTopDetail.setObjectName(u"themeSettingsTopDetail")
        self.themeSettingsTopDetail.setMaximumSize(QSize(16777215, 3))
        self.themeSettingsTopDetail.setFrameShape(QFrame.Shape.NoFrame)
        self.themeSettingsTopDetail.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout_7.addWidget(self.themeSettingsTopDetail)

        self.contentSettings = QFrame(self.extraRightBox)
        self.contentSettings.setObjectName(u"contentSettings")
        self.contentSettings.setFrameShape(QFrame.Shape.NoFrame)
        self.contentSettings.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.contentSettings)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.topMenus = QFrame(self.contentSettings)
        self.topMenus.setObjectName(u"topMenus")
        self.topMenus.setFrameShape(QFrame.Shape.NoFrame)
        self.topMenus.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_14 = QVBoxLayout(self.topMenus)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.btn_message = QPushButton(self.topMenus)
        self.btn_message.setObjectName(u"btn_message")
        sizePolicy.setHeightForWidth(self.btn_message.sizePolicy().hasHeightForWidth())
        self.btn_message.setSizePolicy(sizePolicy)
        self.btn_message.setMinimumSize(QSize(0, 45))
        self.btn_message.setFont(font)
        self.btn_message.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_message.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_message.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-envelope-open.png);")

        self.verticalLayout_14.addWidget(self.btn_message)

        self.btn_print = QPushButton(self.topMenus)
        self.btn_print.setObjectName(u"btn_print")
        sizePolicy.setHeightForWidth(self.btn_print.sizePolicy().hasHeightForWidth())
        self.btn_print.setSizePolicy(sizePolicy)
        self.btn_print.setMinimumSize(QSize(0, 45))
        self.btn_print.setFont(font)
        self.btn_print.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_print.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_print.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-print.png);")

        self.verticalLayout_14.addWidget(self.btn_print)

        self.btn_logout = QPushButton(self.topMenus)
        self.btn_logout.setObjectName(u"btn_logout")
        sizePolicy.setHeightForWidth(self.btn_logout.sizePolicy().hasHeightForWidth())
        self.btn_logout.setSizePolicy(sizePolicy)
        self.btn_logout.setMinimumSize(QSize(0, 45))
        self.btn_logout.setFont(font)
        self.btn_logout.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_logout.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.btn_logout.setStyleSheet(u"background-image: url(:/icons/images/icons/cil-account-logout.png);")

        self.verticalLayout_14.addWidget(self.btn_logout)


        self.verticalLayout_13.addWidget(self.topMenus, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_7.addWidget(self.contentSettings)


        self.horizontalLayout_4.addWidget(self.extraRightBox)


        self.verticalLayout_6.addWidget(self.content)

        self.bottomBar = QFrame(self.contentBottom)
        self.bottomBar.setObjectName(u"bottomBar")
        self.bottomBar.setMinimumSize(QSize(0, 22))
        self.bottomBar.setMaximumSize(QSize(16777215, 22))
        self.bottomBar.setFrameShape(QFrame.Shape.NoFrame)
        self.bottomBar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.bottomBar)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.creditsLabel = QLabel(self.bottomBar)
        self.creditsLabel.setObjectName(u"creditsLabel")
        self.creditsLabel.setMaximumSize(QSize(16777215, 16))
        font5 = QFont()
        font5.setFamilies([u"Segoe UI"])
        font5.setBold(False)
        font5.setItalic(False)
        self.creditsLabel.setFont(font5)
        self.creditsLabel.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.creditsLabel)

        self.version = QLabel(self.bottomBar)
        self.version.setObjectName(u"version")
        self.version.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.version)

        self.frame_size_grip = QFrame(self.bottomBar)
        self.frame_size_grip.setObjectName(u"frame_size_grip")
        self.frame_size_grip.setMinimumSize(QSize(20, 0))
        self.frame_size_grip.setMaximumSize(QSize(20, 16777215))
        self.frame_size_grip.setFrameShape(QFrame.Shape.NoFrame)
        self.frame_size_grip.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_5.addWidget(self.frame_size_grip)


        self.verticalLayout_6.addWidget(self.bottomBar)


        self.verticalLayout_2.addWidget(self.contentBottom)


        self.appLayout.addWidget(self.contentBox)


        self.horizontalLayout_6.addWidget(self.bgApp)

        MainWindow.setCentralWidget(self.styleSheet)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.titleLeftApp.setText(QCoreApplication.translate("MainWindow", u"PyDracula", None))
        self.titleLeftDescription.setText(QCoreApplication.translate("MainWindow", u"Modern GUI / Flat Style", None))
        self.toggleButton.setText(QCoreApplication.translate("MainWindow", u"Hide", None))
        self.btn_home.setText(QCoreApplication.translate("MainWindow", u"Home", None))
        self.btn_additional_information.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.btn_save.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.btn_exit.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.toggleLeftBox.setText(QCoreApplication.translate("MainWindow", u"Left Box", None))
        self.extraLabel.setText(QCoreApplication.translate("MainWindow", u"Left Box", None))
#if QT_CONFIG(tooltip)
        self.extraCloseColumnBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close left box", None))
#endif // QT_CONFIG(tooltip)
        self.extraCloseColumnBtn.setText("")
        self.label_font_title.setText(QCoreApplication.translate("MainWindow", u"\u5b57\u4f53 (Font)", None))
        self.combo_font_family.setItemText(0, QCoreApplication.translate("MainWindow", u"Segoe UI", None))
        self.combo_font_family.setItemText(1, QCoreApplication.translate("MainWindow", u"Microsoft YaHei", None))
        self.combo_font_family.setItemText(2, QCoreApplication.translate("MainWindow", u"SimSun", None))
        self.combo_font_family.setItemText(3, QCoreApplication.translate("MainWindow", u"Consolas", None))

        self.label_line_title.setText(QCoreApplication.translate("MainWindow", u"\u884c\u95f4\u8ddd (Line Spacing)", None))
        self.label_line_value.setText(QCoreApplication.translate("MainWindow", u"20", None))
        self.label_size_title.setText(QCoreApplication.translate("MainWindow", u"\u5b57\u4f53\u5927\u5c0f (Font Size)", None))
        self.label_size_value.setText(QCoreApplication.translate("MainWindow", u"12", None))
        self.label_margin_title.setText(QCoreApplication.translate("MainWindow", u"\u5de6\u53f3\u95f4\u8ddd (Margins)", None))
        self.label_margin_value.setText(QCoreApplication.translate("MainWindow", u"20", None))
        self.titleRightInfo.setText(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u5c0f\u8bf4:xxxx", None))
#if QT_CONFIG(tooltip)
        self.settingsTopBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Settings", None))
#endif // QT_CONFIG(tooltip)
        self.settingsTopBtn.setText("")
#if QT_CONFIG(tooltip)
        self.minimizeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.minimizeAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.maximizeRestoreAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Maximize", None))
#endif // QT_CONFIG(tooltip)
        self.maximizeRestoreAppBtn.setText("")
#if QT_CONFIG(tooltip)
        self.closeAppBtn.setToolTip(QCoreApplication.translate("MainWindow", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.closeAppBtn.setText("")
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"\u65b0\u589e\u4e66\u7c4d", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"\u5220\u9664\u4e66\u7c4d", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5f00\u4e66\u7c4d", None))
        self.btn_novel_config.setText(QCoreApplication.translate("MainWindow", u"\u5c0f\u8bf4\u914d\u7f6e", None))
        self.btn_novel_outline.setText(QCoreApplication.translate("MainWindow", u"\u67e5\u770b\u7b80\u8ff0", None))
        self.btn_roles.setText(QCoreApplication.translate("MainWindow", u"\u89d2\u8272\u7ba1\u7406", None))
        self.btn_promp.setText(QCoreApplication.translate("MainWindow", u"\u63d0\u793a\u8bcd\u7ba1\u7406", None))
        self.btn_ai.setText(QCoreApplication.translate("MainWindow", u"AI\u4f7f\u7528", None))
        self.btn_ai_show.setText(QCoreApplication.translate("MainWindow", u"AI\u5c55\u793a", None))
        self.btn_chapter.setText(QCoreApplication.translate("MainWindow", u"\u751f\u6210\u7ae0\u8282", None))
        self.btn_stop.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62\u751f\u6210", None))
        self.btn_novel_close.setText(QCoreApplication.translate("MainWindow", u"\u5173\u95ed\u5c0f\u8bf4", None))
        self.label_chapter_title.setText(QCoreApplication.translate("MainWindow", u"\u7ae0\u8282\u5217\u8868", None))
        self.add_chapter.setText(QCoreApplication.translate("MainWindow", u"+ \u65b0\u589e\u7ae0\u8282", None))
        self.delete_chapter.setText(QCoreApplication.translate("MainWindow", u"- \u5220\u9664\u7ae0\u8282", None))
        self.plainTextEdit_novel_content.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'JetBrains Mono','Consolas','monospace'; font-size:14px; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-family:'Segoe UI'; font-size:10pt;\"><br /></p></body></html>", None))
        self.btn_select_chapters.setText(QCoreApplication.translate("MainWindow", u"\U0001f4da \U000081ea\U00005b9a\U00004e49\U00007ae0\U00008282", None))
        self.btn_ai_save.setText(QCoreApplication.translate("MainWindow", u"\u540c\u6b65\u6570\u636e", None))
        self.btn_ai_clear.setText(QCoreApplication.translate("MainWindow", u"\U0001f191\U00006e05\U00007a7a\U0000914d\U00007f6e", None))
        self.label_core_roles_title.setText(QCoreApplication.translate("MainWindow", u"\u6838\u5fc3\u89d2\u8272", None))
        self.checkBox_core_1.setText(QCoreApplication.translate("MainWindow", u"\u4e3b\u89d2 A", None))
        self.checkBox_core_2.setText(QCoreApplication.translate("MainWindow", u"\u4e3b\u89d2 B", None))
        self.label_extra_roles_title.setText(QCoreApplication.translate("MainWindow", u"\u9f99\u5957\u89d2\u8272", None))
        self.checkBox_extra_1.setText(QCoreApplication.translate("MainWindow", u"\u8def\u4eba\u7532", None))
        self.checkBox_extra_2.setText(QCoreApplication.translate("MainWindow", u"\u5e97\u5458\u4e59", None))
        self.plainTextEdit_ai_guidance.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u5728\u6b64\u8f93\u5165\u5176\u4ed6\u6307\u5bfc\u610f\u89c1...", None))
        self.comboBox_ai_templates.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u9009\u62e9\u63d0\u793a\u8bcd\u6a21\u677f", None))
        self.btn_use_temp.setText(QCoreApplication.translate("MainWindow", u"\u4f7f\u7528", None))
        self.btn_preview_temp.setText(QCoreApplication.translate("MainWindow", u"\u9884\u89c8", None))
        self.lineEdit_ai_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8f93\u5165\u6d88\u606f...", None))
        self.pushButton_ai_send.setText(QCoreApplication.translate("MainWindow", u"\u53d1\u9001", None))
        self.label_chapter_title_2.setText(QCoreApplication.translate("MainWindow", u"\u5176\u4ed6\u4fe1\u606f", None))
        self.add_additional.setText(QCoreApplication.translate("MainWindow", u"+ \u65b0\u589e\u4fe1\u606f", None))
        self.delete_additional.setText(QCoreApplication.translate("MainWindow", u"- \u5220\u9664\u4fe1\u606f", None))
        self.add_info_text.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'JetBrains Mono','Consolas','monospace'; font-size:14px; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:16pt;\">asdfasdfqwer</span></p></body></html>", None))
        self.btn_message.setText(QCoreApplication.translate("MainWindow", u"Message", None))
        self.btn_print.setText(QCoreApplication.translate("MainWindow", u"Print", None))
        self.btn_logout.setText(QCoreApplication.translate("MainWindow", u"Logout", None))
        self.creditsLabel.setText(QCoreApplication.translate("MainWindow", u"By: Wanderson M. Pimenta", None))
        self.version.setText(QCoreApplication.translate("MainWindow", u"v1.0.3", None))
    # retranslateUi

