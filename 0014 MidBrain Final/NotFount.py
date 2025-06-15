# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'gui.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QListWidget, QListWidgetItem, QMainWindow,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1175, 731)
        MainWindow.setMinimumSize(QSize(1175, 0))
        MainWindow.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        MainWindow.setMouseTracking(True)
        MainWindow.setStyleSheet(u"*{\n"
"	background-color: transparent;\n"
"	border : none;\n"
"	padding : 0;\n"
"	margin : 0;\n"
"	color:black;\n"
"}\n"
"\n"
"#centralwidget{\n"
"	background-color: #f4f4f6 ;\n"
"}\n"
"\n"
"QScrollArea {\n"
"    border: none;\n"
"}\n"
"\n"
"QScrollBar:vertical, QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ececec;\n"
"    width: 3px;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical, QScrollBar::handle:horizontal {\n"
"    background: #c8c8c8;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"\n"
"#header #left_header #name{\n"
"	font-size: 14px;\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"#windowBtns #closeBtnContainer:hover{\n"
"	background-color: red;\n"
"}\n"
"\n"
"#windowBtns #maximizeBtnContainer:hover, #windowBtns #minimizeBtnContainer:hover{\n"
"	background-color: #e6e8eb;\n"
"}\n"
"\n"
"#mainBody #leftMenu{\n"
"	background-color:  #f2f2f2 \n"
"}\n"
"\n"
"#mainBody #leftMenu QPushButton{\n"
"	text-align: left;\n"
"	padding: 10px 10px;\n"
"	margin: 2px;\n"
"	border-top-lef"
                        "t-radius:20px;\n"
"	border-bottom-left-radius:20px;\n"
"}\n"
"\n"
"#mainBody #leftMenu QPushButton:hover{\n"
"	background-color: #e6e8eb;\n"
"}\n"
"\n"
"\n"
"#alertsNNotifications{\n"
"	background-color:white;\n"
"	padding:10px 10px;\n"
"	border-radius: 22px;\n"
"}\n"
"\n"
"#alertsNNotifications:hover{\n"
"	background-color: #e6e8eb;\n"
"}\n"
"\n"
"#banner{\n"
"	background-color: white;\n"
"	border-radius: 10px;\n"
"}\n"
"\n"
"#MidBrain{\n"
"	font-size: 40px;\n"
"	font-weight: bold;\n"
"	color: rgb(126, 34, 206);\n"
"}\n"
"\n"
"#description{\n"
"	font-size: 14px;\n"
"}\n"
"\n"
"#AboutUs{\n"
"	border: 2px solid rgb(126, 34, 206);\n"
"	color: rgb(126, 34, 206);\n"
"	padding: 7px 15px;\n"
"	border-radius: 17px;\n"
"	font-weight:bold;\n"
"}\n"
"\n"
"#AboutUs:hover{\n"
"	background-color: rgb(126, 34, 206);\n"
"	color:white;\n"
"}\n"
"\n"
"#featuresRectangles > QWidget{\n"
"	background-color:white;\n"
"}\n"
"\n"
"\n"
"#lowerContent QPushButton, #scanPage1, #scanPage2, #scanPage3, #scanPage4, #scanPage5, #realTimeBt"
                        "n, #fetchJunkFilesBtn, #widget_231 QPushButton{\n"
"	border: 2px solid rgb(126, 34, 206);\n"
"	padding: 7px 10px;\n"
"	border-radius: 17px;\n"
"	font-weight : bold;\n"
"	color: rgb(126, 34, 206);\n"
"}\n"
"\n"
"#lowerContent QPushButton:hover, #scanPage1:hover, #scanPage2:hover, #scanPage3:hover, #scanPage4:hover, #scanPage5:hover, #realTimeBtn:hover, #fetchJunkFilesBtn:hover, #widget_231 QPushButton:hover{\n"
"	background-color:rgb(126, 34, 206) ;\n"
"	color: white;\n"
"}\n"
"\n"
"#label_9,#label_10,#label_11,#label_12,#label_13,#label_14{\n"
"	font-size:17px;	\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"#left1, #right1, #left2, #right2,  #left3, #right3, #left4, #right4, #left5, #right5, #centerCard1{\n"
"	background-color: white;\n"
"	border-radius: 10px;\n"
"}\n"
"\n"
"#pageHeading1, #pageHeading2, #pageHeading3, #pageHeading4, #pageHeading5, #pageHeading6, #pageHeading7{\n"
"	font-weight: bold;\n"
"	font-size: 22px;\n"
"	color: rgb(126, 34, 206);\n"
"}\n"
"\n"
"#percent1, #percent2, #percent3, #percent4, #perc"
                        "ent5{\n"
"	font-weight: bold;\n"
"	font-size: 40px;\n"
"	color: rgb(126, 34, 206);\n"
"}\n"
"\n"
"#circle1, #circle2, #circle3, #circle4, #circle5{\n"
"	border: 2px solid rgb(126, 34, 206);\n"
"	border-radius:75px;\n"
"}\n"
"\n"
"#data1 QLabel, #data2 QLabel, #data3 QLabel, #data4 QLabel, #data5 QLabel{\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"#left1 QPushButton, #left2 QPushButton, #left3 QPushButton, #left4 QPushButton, #left5 QPushButton, #widget_238 QPushButton, #widget_254 QPushButton, #widget_269 QPushButton, #widget_284 QPushButton, #widget_299 QPushButton{\n"
"	background-color: #f4f4f6 ;\n"
"	padding: 10px 15px;\n"
"	border-radius: 21px;\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"#left1 QPushButton:hover, #left2 QPushButton:hover, #left3 QPushButton:hover, #left4 QPushButton:hover, #left5 QPushButton:hover, #widget_238 QPushButton:hover, #widget_254 QPushButton:hover, #widget_269 QPushButton:hover, #widget_284 QPushButton:hover, #widget_299 QPushButton:hover{\n"
"	background-color: #e6"
                        "e8eb;\n"
"}\n"
"\n"
"#EveryThingLooksGoodLabel1, #EveryThingLooksGoodLabel2, #EveryThingLooksGoodLabel3, #SuccessLabel4, #SuccessLabel5{\n"
"	color:  rgb(126, 34, 206);\n"
"	font-weight : bold;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"#DangerLabel1, #DangerLabel2, #DangerLabel3{\n"
"	color: red;\n"
"	font-weight : bold;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"#widget_232{\n"
"	background-color: white;\n"
"	border-radius: 20px;\n"
"}\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.header = QWidget(self.centralwidget)
        self.header.setObjectName(u"header")
        self.header.setMinimumSize(QSize(0, 30))
        self.header.setMaximumSize(QSize(16777215, 30))
        self.horizontalLayout = QHBoxLayout(self.header)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(10, 0, 0, 0)
        self.left_header = QWidget(self.header)
        self.left_header.setObjectName(u"left_header")
        self.horizontalLayout_2 = QHBoxLayout(self.left_header)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.widget_5 = QWidget(self.left_header)
        self.widget_5.setObjectName(u"widget_5")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_5.setSpacing(7)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.logoContainer = QFrame(self.widget_5)
        self.logoContainer.setObjectName(u"logoContainer")
        self.logoContainer.setFrameShape(QFrame.StyledPanel)
        self.logoContainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.logoContainer)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.logo = QLabel(self.logoContainer)
        self.logo.setObjectName(u"logo")
        self.logo.setMinimumSize(QSize(25, 20))
        self.logo.setMaximumSize(QSize(25, 20))
        self.logo.setPixmap(QPixmap(u":/images/resources/images/Logo.png"))
        self.logo.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.logo)


        self.horizontalLayout_5.addWidget(self.logoContainer)

        self.nameContainer = QFrame(self.widget_5)
        self.nameContainer.setObjectName(u"nameContainer")
        self.nameContainer.setFrameShape(QFrame.StyledPanel)
        self.nameContainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.nameContainer)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.name = QLabel(self.nameContainer)
        self.name.setObjectName(u"name")
        self.name.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_4.addWidget(self.name)


        self.horizontalLayout_5.addWidget(self.nameContainer)


        self.horizontalLayout_2.addWidget(self.widget_5, 0, Qt.AlignLeft)


        self.horizontalLayout.addWidget(self.left_header)

        self.right_header = QWidget(self.header)
        self.right_header.setObjectName(u"right_header")
        self.horizontalLayout_6 = QHBoxLayout(self.right_header)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.windowBtns = QWidget(self.right_header)
        self.windowBtns.setObjectName(u"windowBtns")
        self.windowBtns.setMinimumSize(QSize(175, 0))
        self.horizontalLayout_10 = QHBoxLayout(self.windowBtns)
        self.horizontalLayout_10.setSpacing(1)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.minimizeBtnContainer = QFrame(self.windowBtns)
        self.minimizeBtnContainer.setObjectName(u"minimizeBtnContainer")
        self.minimizeBtnContainer.setMinimumSize(QSize(0, 0))
        self.minimizeBtnContainer.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.minimizeBtnContainer.setFrameShape(QFrame.StyledPanel)
        self.minimizeBtnContainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.minimizeBtnContainer)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.minimizeBtn = QPushButton(self.minimizeBtnContainer)
        self.minimizeBtn.setObjectName(u"minimizeBtn")
        self.minimizeBtn.setMinimumSize(QSize(0, 30))
        self.minimizeBtn.setMaximumSize(QSize(16777215, 30))
        self.minimizeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/feather/resources/feather/chevron-down.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.minimizeBtn.setIcon(icon)
        self.minimizeBtn.setIconSize(QSize(25, 25))

        self.horizontalLayout_7.addWidget(self.minimizeBtn)


        self.horizontalLayout_10.addWidget(self.minimizeBtnContainer)

        self.maximizeBtnContainer = QFrame(self.windowBtns)
        self.maximizeBtnContainer.setObjectName(u"maximizeBtnContainer")
        self.maximizeBtnContainer.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.maximizeBtnContainer.setFrameShape(QFrame.StyledPanel)
        self.maximizeBtnContainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.maximizeBtnContainer)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.maximizeBtn = QPushButton(self.maximizeBtnContainer)
        self.maximizeBtn.setObjectName(u"maximizeBtn")
        self.maximizeBtn.setMinimumSize(QSize(0, 30))
        self.maximizeBtn.setMaximumSize(QSize(16777215, 30))
        self.maximizeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u":/feather/resources/feather/chevron-up.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.maximizeBtn.setIcon(icon1)
        self.maximizeBtn.setIconSize(QSize(25, 25))

        self.horizontalLayout_8.addWidget(self.maximizeBtn)


        self.horizontalLayout_10.addWidget(self.maximizeBtnContainer)

        self.closeBtnContainer = QFrame(self.windowBtns)
        self.closeBtnContainer.setObjectName(u"closeBtnContainer")
        self.closeBtnContainer.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.closeBtnContainer.setFrameShape(QFrame.StyledPanel)
        self.closeBtnContainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.closeBtnContainer)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.closeBtn = QPushButton(self.closeBtnContainer)
        self.closeBtn.setObjectName(u"closeBtn")
        self.closeBtn.setMinimumSize(QSize(0, 30))
        self.closeBtn.setMaximumSize(QSize(16777215, 30))
        self.closeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon2 = QIcon()
        icon2.addFile(u":/FontAwesome/resources/FontAwesome/x.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.closeBtn.setIcon(icon2)
        self.closeBtn.setIconSize(QSize(17, 17))

        self.horizontalLayout_9.addWidget(self.closeBtn)


        self.horizontalLayout_10.addWidget(self.closeBtnContainer)


        self.horizontalLayout_6.addWidget(self.windowBtns, 0, Qt.AlignRight)


        self.horizontalLayout.addWidget(self.right_header)


        self.verticalLayout.addWidget(self.header)

        self.mainBody = QWidget(self.centralwidget)
        self.mainBody.setObjectName(u"mainBody")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.mainBody.sizePolicy().hasHeightForWidth())
        self.mainBody.setSizePolicy(sizePolicy)
        self.mainBody.setSizeIncrement(QSize(0, 0))
        self.horizontalLayout_11 = QHBoxLayout(self.mainBody)
        self.horizontalLayout_11.setSpacing(0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.leftMenu = QWidget(self.mainBody)
        self.leftMenu.setObjectName(u"leftMenu")
        self.leftMenu.setMinimumSize(QSize(0, 0))
        self.leftMenu.setMaximumSize(QSize(40, 16777215))
        self.horizontalLayout_12 = QHBoxLayout(self.leftMenu)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.leftMenuSubContainer = QWidget(self.leftMenu)
        self.leftMenuSubContainer.setObjectName(u"leftMenuSubContainer")
        self.verticalLayout_2 = QVBoxLayout(self.leftMenuSubContainer)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.upperBtns = QWidget(self.leftMenuSubContainer)
        self.upperBtns.setObjectName(u"upperBtns")
        sizePolicy.setHeightForWidth(self.upperBtns.sizePolicy().hasHeightForWidth())
        self.upperBtns.setSizePolicy(sizePolicy)
        self.horizontalLayout_13 = QHBoxLayout(self.upperBtns)
        self.horizontalLayout_13.setSpacing(0)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.upperBtnsContainer = QWidget(self.upperBtns)
        self.upperBtnsContainer.setObjectName(u"upperBtnsContainer")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.upperBtnsContainer.sizePolicy().hasHeightForWidth())
        self.upperBtnsContainer.setSizePolicy(sizePolicy1)
        self.upperBtnsContainer.setMinimumSize(QSize(200, 0))
        self.upperBtnsContainer.setMaximumSize(QSize(200, 16777215))
        self.verticalLayout_3 = QVBoxLayout(self.upperBtnsContainer)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.upperBtnsContainer)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_24 = QHBoxLayout(self.frame)
        self.horizontalLayout_24.setSpacing(0)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.menuBtn = QPushButton(self.frame)
        self.menuBtn.setObjectName(u"menuBtn")
        icon3 = QIcon()
        icon3.addFile(u":/feather/resources/feather/menu.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.menuBtn.setIcon(icon3)
        self.menuBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_24.addWidget(self.menuBtn)


        self.verticalLayout_3.addWidget(self.frame)

        self.frame_1 = QFrame(self.upperBtnsContainer)
        self.frame_1.setObjectName(u"frame_1")
        self.frame_1.setFrameShape(QFrame.StyledPanel)
        self.frame_1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.frame_1)
        self.horizontalLayout_14.setSpacing(0)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.HomeBtn = QPushButton(self.frame_1)
        self.HomeBtn.setObjectName(u"HomeBtn")
        icon4 = QIcon()
        icon4.addFile(u":/feather/resources/feather/home.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.HomeBtn.setIcon(icon4)
        self.HomeBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_14.addWidget(self.HomeBtn)


        self.verticalLayout_3.addWidget(self.frame_1)

        self.frame_2 = QFrame(self.upperBtnsContainer)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_15 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_15.setSpacing(0)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.ScanSystemBtn = QPushButton(self.frame_2)
        self.ScanSystemBtn.setObjectName(u"ScanSystemBtn")
        icon5 = QIcon()
        icon5.addFile(u":/FontAwesome/resources/FontAwesome/computer.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.ScanSystemBtn.setIcon(icon5)
        self.ScanSystemBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_15.addWidget(self.ScanSystemBtn)


        self.verticalLayout_3.addWidget(self.frame_2)

        self.frame_3 = QFrame(self.upperBtnsContainer)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_16 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_16.setSpacing(0)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.ScanDirectoryBtn = QPushButton(self.frame_3)
        self.ScanDirectoryBtn.setObjectName(u"ScanDirectoryBtn")
        icon6 = QIcon()
        icon6.addFile(u":/feather/resources/feather/folder.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.ScanDirectoryBtn.setIcon(icon6)
        self.ScanDirectoryBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_16.addWidget(self.ScanDirectoryBtn)


        self.verticalLayout_3.addWidget(self.frame_3)

        self.frame_4 = QFrame(self.upperBtnsContainer)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_17 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_17.setSpacing(0)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.ScanFileBtn = QPushButton(self.frame_4)
        self.ScanFileBtn.setObjectName(u"ScanFileBtn")
        icon7 = QIcon()
        icon7.addFile(u":/feather/resources/feather/file-text.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.ScanFileBtn.setIcon(icon7)
        self.ScanFileBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_17.addWidget(self.ScanFileBtn)


        self.verticalLayout_3.addWidget(self.frame_4)

        self.frame_5 = QFrame(self.upperBtnsContainer)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_18.setSpacing(0)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.JunkFileBtn = QPushButton(self.frame_5)
        self.JunkFileBtn.setObjectName(u"JunkFileBtn")
        icon8 = QIcon()
        icon8.addFile(u":/feather/resources/feather/trash-2.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.JunkFileBtn.setIcon(icon8)
        self.JunkFileBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_18.addWidget(self.JunkFileBtn)


        self.verticalLayout_3.addWidget(self.frame_5)

        self.frame_6 = QFrame(self.upperBtnsContainer)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_19.setSpacing(0)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.RamBoostBtn = QPushButton(self.frame_6)
        self.RamBoostBtn.setObjectName(u"RamBoostBtn")
        icon9 = QIcon()
        icon9.addFile(u":/feather/resources/feather/trending-up.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.RamBoostBtn.setIcon(icon9)
        self.RamBoostBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_19.addWidget(self.RamBoostBtn)


        self.verticalLayout_3.addWidget(self.frame_6)

        self.frame_7 = QFrame(self.upperBtnsContainer)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_20.setSpacing(0)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.RealTimeBtn = QPushButton(self.frame_7)
        self.RealTimeBtn.setObjectName(u"RealTimeBtn")
        icon10 = QIcon()
        icon10.addFile(u":/feather/resources/feather/eye.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.RealTimeBtn.setIcon(icon10)
        self.RealTimeBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_20.addWidget(self.RealTimeBtn)


        self.verticalLayout_3.addWidget(self.frame_7)


        self.horizontalLayout_13.addWidget(self.upperBtnsContainer, 0, Qt.AlignLeft|Qt.AlignTop)


        self.verticalLayout_2.addWidget(self.upperBtns)

        self.lowerBtns = QWidget(self.leftMenuSubContainer)
        self.lowerBtns.setObjectName(u"lowerBtns")
        self.horizontalLayout_21 = QHBoxLayout(self.lowerBtns)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.lowerBtnsContainer = QWidget(self.lowerBtns)
        self.lowerBtnsContainer.setObjectName(u"lowerBtnsContainer")
        self.lowerBtnsContainer.setMinimumSize(QSize(200, 0))
        self.lowerBtnsContainer.setMaximumSize(QSize(200, 16777215))
        self.verticalLayout_5 = QVBoxLayout(self.lowerBtnsContainer)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 50, 0, 0)
        self.frame_9 = QFrame(self.lowerBtnsContainer)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_23 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_23.setSpacing(0)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.pushButton_2 = QPushButton(self.frame_9)
        self.pushButton_2.setObjectName(u"pushButton_2")
        icon11 = QIcon()
        icon11.addFile(u":/feather/resources/feather/bell.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon11)
        self.pushButton_2.setIconSize(QSize(24, 24))

        self.horizontalLayout_23.addWidget(self.pushButton_2)


        self.verticalLayout_5.addWidget(self.frame_9)

        self.frame_8 = QFrame(self.lowerBtnsContainer)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_22 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_22.setSpacing(0)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.SettingsBtn = QPushButton(self.frame_8)
        self.SettingsBtn.setObjectName(u"SettingsBtn")
        icon12 = QIcon()
        icon12.addFile(u":/feather/resources/feather/settings.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.SettingsBtn.setIcon(icon12)
        self.SettingsBtn.setIconSize(QSize(24, 24))

        self.horizontalLayout_22.addWidget(self.SettingsBtn)


        self.verticalLayout_5.addWidget(self.frame_8)


        self.horizontalLayout_21.addWidget(self.lowerBtnsContainer, 0, Qt.AlignLeft|Qt.AlignBottom)


        self.verticalLayout_2.addWidget(self.lowerBtns)


        self.horizontalLayout_12.addWidget(self.leftMenuSubContainer)


        self.horizontalLayout_11.addWidget(self.leftMenu)

        self.mainContent = QWidget(self.mainBody)
        self.mainContent.setObjectName(u"mainContent")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.mainContent.sizePolicy().hasHeightForWidth())
        self.mainContent.setSizePolicy(sizePolicy2)
        self.horizontalLayout_25 = QHBoxLayout(self.mainContent)
        self.horizontalLayout_25.setSpacing(0)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(self.mainContent)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.HomePage = QWidget()
        self.HomePage.setObjectName(u"HomePage")
        self.horizontalLayout_26 = QHBoxLayout(self.HomePage)
        self.horizontalLayout_26.setSpacing(0)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.scrollArea = QScrollArea(self.HomePage)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 1132, 1000))
        self.horizontalLayout_27 = QHBoxLayout(self.scrollAreaWidgetContents)
        self.horizontalLayout_27.setSpacing(0)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(0, 0, 5, 0)
        self.HomePageSubContainer = QWidget(self.scrollAreaWidgetContents)
        self.HomePageSubContainer.setObjectName(u"HomePageSubContainer")
        self.HomePageSubContainer.setMinimumSize(QSize(0, 1000))
        self.HomePageSubContainer.setMaximumSize(QSize(16777215, 0))
        self.horizontalLayout_28 = QHBoxLayout(self.HomePageSubContainer)
        self.horizontalLayout_28.setSpacing(0)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.centerContent = QWidget(self.HomePageSubContainer)
        self.centerContent.setObjectName(u"centerContent")
        self.centerContent.setMinimumSize(QSize(950, 827))
        self.centerContent.setMaximumSize(QSize(950, 827))
        self.horizontalLayout_29 = QHBoxLayout(self.centerContent)
        self.horizontalLayout_29.setSpacing(0)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(5, 47, 5, 0)
        self.widget = QWidget(self.centerContent)
        self.widget.setObjectName(u"widget")
        self.verticalLayout_4 = QVBoxLayout(self.widget)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.headerContent = QWidget(self.widget)
        self.headerContent.setObjectName(u"headerContent")
        self.headerContent.setMinimumSize(QSize(0, 50))
        self.headerContent.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_30 = QHBoxLayout(self.headerContent)
        self.horizontalLayout_30.setSpacing(0)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.widget_2 = QWidget(self.headerContent)
        self.widget_2.setObjectName(u"widget_2")
        self.horizontalLayout_31 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_31.setSpacing(0)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.widget_7 = QWidget(self.widget_2)
        self.widget_7.setObjectName(u"widget_7")
        self.horizontalLayout_32 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_32.setSpacing(7)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.horizontalLayout_32.setContentsMargins(0, 0, 0, 0)
        self.widget_8 = QWidget(self.widget_7)
        self.widget_8.setObjectName(u"widget_8")
        self.horizontalLayout_33 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_33.setSpacing(0)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.horizontalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.widget_8)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(35, 35))
        self.label.setMaximumSize(QSize(35, 35))
        self.label.setPixmap(QPixmap(u":/images/resources/images/User.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout_33.addWidget(self.label)


        self.horizontalLayout_32.addWidget(self.widget_8)

        self.widget_9 = QWidget(self.widget_7)
        self.widget_9.setObjectName(u"widget_9")
        self.horizontalLayout_34 = QHBoxLayout(self.widget_9)
        self.horizontalLayout_34.setSpacing(0)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.widget_9)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_34.addWidget(self.label_2)


        self.horizontalLayout_32.addWidget(self.widget_9)


        self.horizontalLayout_31.addWidget(self.widget_7, 0, Qt.AlignLeft)


        self.horizontalLayout_30.addWidget(self.widget_2)

        self.widget_6 = QWidget(self.headerContent)
        self.widget_6.setObjectName(u"widget_6")
        self.horizontalLayout_35 = QHBoxLayout(self.widget_6)
        self.horizontalLayout_35.setSpacing(0)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.horizontalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.widget_10 = QWidget(self.widget_6)
        self.widget_10.setObjectName(u"widget_10")
        self.horizontalLayout_36 = QHBoxLayout(self.widget_10)
        self.horizontalLayout_36.setSpacing(0)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_36.setContentsMargins(0, 0, 0, 0)
        self.alertsNNotifications = QPushButton(self.widget_10)
        self.alertsNNotifications.setObjectName(u"alertsNNotifications")
        self.alertsNNotifications.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.alertsNNotifications.setIcon(icon11)
        self.alertsNNotifications.setIconSize(QSize(24, 24))

        self.horizontalLayout_36.addWidget(self.alertsNNotifications)


        self.horizontalLayout_35.addWidget(self.widget_10, 0, Qt.AlignRight)


        self.horizontalLayout_30.addWidget(self.widget_6)


        self.verticalLayout_4.addWidget(self.headerContent)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.middleContent = QWidget(self.widget)
        self.middleContent.setObjectName(u"middleContent")
        self.horizontalLayout_37 = QHBoxLayout(self.middleContent)
        self.horizontalLayout_37.setSpacing(0)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.horizontalLayout_37.setContentsMargins(0, 0, 0, 0)
        self.banner = QWidget(self.middleContent)
        self.banner.setObjectName(u"banner")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.banner.sizePolicy().hasHeightForWidth())
        self.banner.setSizePolicy(sizePolicy3)
        self.banner.setMinimumSize(QSize(0, 300))
        self.banner.setMaximumSize(QSize(16777215, 300))
        self.horizontalLayout_38 = QHBoxLayout(self.banner)
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.widget_3 = QWidget(self.banner)
        self.widget_3.setObjectName(u"widget_3")
        self.horizontalLayout_40 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.widget_12 = QWidget(self.widget_3)
        self.widget_12.setObjectName(u"widget_12")
        self.widget_12.setMinimumSize(QSize(425, 0))
        self.widget_12.setMaximumSize(QSize(425, 175))
        self.verticalLayout_6 = QVBoxLayout(self.widget_12)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.widget_15 = QWidget(self.widget_12)
        self.widget_15.setObjectName(u"widget_15")
        self.horizontalLayout_42 = QHBoxLayout(self.widget_15)
        self.horizontalLayout_42.setSpacing(0)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(0, 0, 0, 0)
        self.frame_10 = QFrame(self.widget_15)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setFrameShape(QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_43 = QHBoxLayout(self.frame_10)
        self.horizontalLayout_43.setSpacing(0)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalLayout_43.setContentsMargins(0, 0, 0, 0)
        self.MidBrain = QLabel(self.frame_10)
        self.MidBrain.setObjectName(u"MidBrain")

        self.horizontalLayout_43.addWidget(self.MidBrain)


        self.horizontalLayout_42.addWidget(self.frame_10)


        self.verticalLayout_6.addWidget(self.widget_15)

        self.widget_14 = QWidget(self.widget_12)
        self.widget_14.setObjectName(u"widget_14")
        self.horizontalLayout_44 = QHBoxLayout(self.widget_14)
        self.horizontalLayout_44.setSpacing(0)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.horizontalLayout_44.setContentsMargins(0, 0, 0, 0)
        self.frame_11 = QFrame(self.widget_14)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_45 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_45.setSpacing(0)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.horizontalLayout_45.setContentsMargins(0, 0, 0, 0)
        self.description = QLabel(self.frame_11)
        self.description.setObjectName(u"description")
        self.description.setCursor(QCursor(Qt.CursorShape.ArrowCursor))

        self.horizontalLayout_45.addWidget(self.description)


        self.horizontalLayout_44.addWidget(self.frame_11)


        self.verticalLayout_6.addWidget(self.widget_14)

        self.widget_16 = QWidget(self.widget_12)
        self.widget_16.setObjectName(u"widget_16")
        self.horizontalLayout_46 = QHBoxLayout(self.widget_16)
        self.horizontalLayout_46.setSpacing(0)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.horizontalLayout_46.setContentsMargins(0, 0, 0, 0)
        self.frame_12 = QFrame(self.widget_16)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_47 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_47.setSpacing(0)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.AboutUs = QPushButton(self.frame_12)
        self.AboutUs.setObjectName(u"AboutUs")
        self.AboutUs.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_47.addWidget(self.AboutUs)


        self.horizontalLayout_46.addWidget(self.frame_12, 0, Qt.AlignLeft)


        self.verticalLayout_6.addWidget(self.widget_16)


        self.horizontalLayout_40.addWidget(self.widget_12, 0, Qt.AlignRight)


        self.horizontalLayout_38.addWidget(self.widget_3)

        self.widget_11 = QWidget(self.banner)
        self.widget_11.setObjectName(u"widget_11")
        self.horizontalLayout_39 = QHBoxLayout(self.widget_11)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.widget_13 = QWidget(self.widget_11)
        self.widget_13.setObjectName(u"widget_13")
        self.horizontalLayout_41 = QHBoxLayout(self.widget_13)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")

        self.horizontalLayout_39.addWidget(self.widget_13)


        self.horizontalLayout_38.addWidget(self.widget_11)


        self.horizontalLayout_37.addWidget(self.banner)


        self.verticalLayout_4.addWidget(self.middleContent, 0, Qt.AlignTop)

        self.verticalSpacer_2 = QSpacerItem(20, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)

        self.lowerContent = QWidget(self.widget)
        self.lowerContent.setObjectName(u"lowerContent")
        self.horizontalLayout_48 = QHBoxLayout(self.lowerContent)
        self.horizontalLayout_48.setSpacing(0)
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.horizontalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.featuresRectangles = QWidget(self.lowerContent)
        self.featuresRectangles.setObjectName(u"featuresRectangles")
        self.gridLayout = QGridLayout(self.featuresRectangles)
        self.gridLayout.setSpacing(10)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.block6 = QWidget(self.featuresRectangles)
        self.block6.setObjectName(u"block6")
        self.block6.setMinimumSize(QSize(310, 175))
        self.block6.setMaximumSize(QSize(310, 175))
        self.horizontalLayout_54 = QHBoxLayout(self.block6)
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.widget_21 = QWidget(self.block6)
        self.widget_21.setObjectName(u"widget_21")
        self.verticalLayout_12 = QVBoxLayout(self.widget_21)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.widget_32 = QWidget(self.widget_21)
        self.widget_32.setObjectName(u"widget_32")
        sizePolicy.setHeightForWidth(self.widget_32.sizePolicy().hasHeightForWidth())
        self.widget_32.setSizePolicy(sizePolicy)
        self.horizontalLayout_72 = QHBoxLayout(self.widget_32)
        self.horizontalLayout_72.setSpacing(0)
        self.horizontalLayout_72.setObjectName(u"horizontalLayout_72")
        self.horizontalLayout_72.setContentsMargins(0, 0, 0, 0)
        self.widget_44 = QWidget(self.widget_32)
        self.widget_44.setObjectName(u"widget_44")
        sizePolicy2.setHeightForWidth(self.widget_44.sizePolicy().hasHeightForWidth())
        self.widget_44.setSizePolicy(sizePolicy2)
        self.verticalLayout_18 = QVBoxLayout(self.widget_44)
        self.verticalLayout_18.setSpacing(0)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.widget_56 = QWidget(self.widget_44)
        self.widget_56.setObjectName(u"widget_56")
        self.horizontalLayout_90 = QHBoxLayout(self.widget_56)
        self.horizontalLayout_90.setSpacing(0)
        self.horizontalLayout_90.setObjectName(u"horizontalLayout_90")
        self.horizontalLayout_90.setContentsMargins(0, 0, 0, 0)
        self.frame_35 = QFrame(self.widget_56)
        self.frame_35.setObjectName(u"frame_35")
        self.frame_35.setFrameShape(QFrame.StyledPanel)
        self.frame_35.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_102 = QHBoxLayout(self.frame_35)
        self.horizontalLayout_102.setSpacing(0)
        self.horizontalLayout_102.setObjectName(u"horizontalLayout_102")
        self.horizontalLayout_102.setContentsMargins(0, 0, 0, 0)
        self.label_14 = QLabel(self.frame_35)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_102.addWidget(self.label_14)


        self.horizontalLayout_90.addWidget(self.frame_35)


        self.verticalLayout_18.addWidget(self.widget_56)

        self.widget_57 = QWidget(self.widget_44)
        self.widget_57.setObjectName(u"widget_57")
        self.horizontalLayout_93 = QHBoxLayout(self.widget_57)
        self.horizontalLayout_93.setSpacing(0)
        self.horizontalLayout_93.setObjectName(u"horizontalLayout_93")
        self.horizontalLayout_93.setContentsMargins(0, 0, 0, 0)
        self.frame_36 = QFrame(self.widget_57)
        self.frame_36.setObjectName(u"frame_36")
        self.frame_36.setFrameShape(QFrame.StyledPanel)
        self.frame_36.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_108 = QHBoxLayout(self.frame_36)
        self.horizontalLayout_108.setSpacing(0)
        self.horizontalLayout_108.setObjectName(u"horizontalLayout_108")
        self.horizontalLayout_108.setContentsMargins(0, 0, 0, 0)
        self.label_20 = QLabel(self.frame_36)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setWordWrap(True)

        self.horizontalLayout_108.addWidget(self.label_20)


        self.horizontalLayout_93.addWidget(self.frame_36)


        self.verticalLayout_18.addWidget(self.widget_57)


        self.horizontalLayout_72.addWidget(self.widget_44)

        self.widget_45 = QWidget(self.widget_32)
        self.widget_45.setObjectName(u"widget_45")
        self.widget_45.setMinimumSize(QSize(100, 0))
        self.widget_45.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_78 = QHBoxLayout(self.widget_45)
        self.horizontalLayout_78.setSpacing(0)
        self.horizontalLayout_78.setObjectName(u"horizontalLayout_78")
        self.horizontalLayout_78.setContentsMargins(0, 0, 0, 0)
        self.frame_24 = QFrame(self.widget_45)
        self.frame_24.setObjectName(u"frame_24")
        self.frame_24.setFrameShape(QFrame.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_84 = QHBoxLayout(self.frame_24)
        self.horizontalLayout_84.setSpacing(0)
        self.horizontalLayout_84.setObjectName(u"horizontalLayout_84")
        self.horizontalLayout_84.setContentsMargins(0, 0, 0, 0)
        self.label_8 = QLabel(self.frame_24)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(65, 65))
        self.label_8.setMaximumSize(QSize(65, 65))
        self.label_8.setPixmap(QPixmap(u":/images/resources/images/realTime.png"))
        self.label_8.setScaledContents(True)

        self.horizontalLayout_84.addWidget(self.label_8)


        self.horizontalLayout_78.addWidget(self.frame_24)


        self.horizontalLayout_72.addWidget(self.widget_45)


        self.verticalLayout_12.addWidget(self.widget_32)

        self.widget_33 = QWidget(self.widget_21)
        self.widget_33.setObjectName(u"widget_33")
        self.widget_33.setMinimumSize(QSize(0, 50))
        self.widget_33.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_60 = QHBoxLayout(self.widget_33)
        self.horizontalLayout_60.setSpacing(0)
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.horizontalLayout_60.setContentsMargins(0, 0, 0, 0)
        self.frame_18 = QFrame(self.widget_33)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setFrameShape(QFrame.StyledPanel)
        self.frame_18.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_66 = QHBoxLayout(self.frame_18)
        self.horizontalLayout_66.setSpacing(0)
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.horizontalLayout_66.setContentsMargins(0, 0, 0, 0)
        self.RealTimeBtn1 = QPushButton(self.frame_18)
        self.RealTimeBtn1.setObjectName(u"RealTimeBtn1")

        self.horizontalLayout_66.addWidget(self.RealTimeBtn1)


        self.horizontalLayout_60.addWidget(self.frame_18)


        self.verticalLayout_12.addWidget(self.widget_33)


        self.horizontalLayout_54.addWidget(self.widget_21)


        self.gridLayout.addWidget(self.block6, 1, 2, 1, 1)

        self.block2 = QWidget(self.featuresRectangles)
        self.block2.setObjectName(u"block2")
        self.block2.setMinimumSize(QSize(310, 175))
        self.block2.setMaximumSize(QSize(310, 175))
        self.horizontalLayout_50 = QHBoxLayout(self.block2)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.widget_17 = QWidget(self.block2)
        self.widget_17.setObjectName(u"widget_17")
        self.verticalLayout_8 = QVBoxLayout(self.widget_17)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.widget_24 = QWidget(self.widget_17)
        self.widget_24.setObjectName(u"widget_24")
        sizePolicy.setHeightForWidth(self.widget_24.sizePolicy().hasHeightForWidth())
        self.widget_24.setSizePolicy(sizePolicy)
        self.horizontalLayout_68 = QHBoxLayout(self.widget_24)
        self.horizontalLayout_68.setSpacing(0)
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.horizontalLayout_68.setContentsMargins(0, 0, 0, 0)
        self.widget_36 = QWidget(self.widget_24)
        self.widget_36.setObjectName(u"widget_36")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.widget_36.sizePolicy().hasHeightForWidth())
        self.widget_36.setSizePolicy(sizePolicy4)
        self.verticalLayout_14 = QVBoxLayout(self.widget_36)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.widget_48 = QWidget(self.widget_36)
        self.widget_48.setObjectName(u"widget_48")
        self.horizontalLayout_86 = QHBoxLayout(self.widget_48)
        self.horizontalLayout_86.setSpacing(0)
        self.horizontalLayout_86.setObjectName(u"horizontalLayout_86")
        self.horizontalLayout_86.setContentsMargins(0, 0, 0, 0)
        self.frame_27 = QFrame(self.widget_48)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setFrameShape(QFrame.StyledPanel)
        self.frame_27.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_98 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_98.setSpacing(0)
        self.horizontalLayout_98.setObjectName(u"horizontalLayout_98")
        self.horizontalLayout_98.setContentsMargins(0, 0, 0, 0)
        self.label_10 = QLabel(self.frame_27)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setWordWrap(True)

        self.horizontalLayout_98.addWidget(self.label_10)


        self.horizontalLayout_86.addWidget(self.frame_27)


        self.verticalLayout_14.addWidget(self.widget_48)

        self.widget_49 = QWidget(self.widget_36)
        self.widget_49.setObjectName(u"widget_49")
        self.horizontalLayout_95 = QHBoxLayout(self.widget_49)
        self.horizontalLayout_95.setSpacing(0)
        self.horizontalLayout_95.setObjectName(u"horizontalLayout_95")
        self.horizontalLayout_95.setContentsMargins(0, 0, 0, 0)
        self.frame_28 = QFrame(self.widget_49)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setFrameShape(QFrame.StyledPanel)
        self.frame_28.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_104 = QHBoxLayout(self.frame_28)
        self.horizontalLayout_104.setSpacing(0)
        self.horizontalLayout_104.setObjectName(u"horizontalLayout_104")
        self.horizontalLayout_104.setContentsMargins(0, 0, 0, 0)
        self.label_16 = QLabel(self.frame_28)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setWordWrap(True)

        self.horizontalLayout_104.addWidget(self.label_16)


        self.horizontalLayout_95.addWidget(self.frame_28)


        self.verticalLayout_14.addWidget(self.widget_49)


        self.horizontalLayout_68.addWidget(self.widget_36)

        self.widget_37 = QWidget(self.widget_24)
        self.widget_37.setObjectName(u"widget_37")
        self.widget_37.setMinimumSize(QSize(100, 0))
        self.widget_37.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_74 = QHBoxLayout(self.widget_37)
        self.horizontalLayout_74.setSpacing(0)
        self.horizontalLayout_74.setObjectName(u"horizontalLayout_74")
        self.horizontalLayout_74.setContentsMargins(0, 0, 0, 0)
        self.frame_20 = QFrame(self.widget_37)
        self.frame_20.setObjectName(u"frame_20")
        self.frame_20.setFrameShape(QFrame.StyledPanel)
        self.frame_20.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_80 = QHBoxLayout(self.frame_20)
        self.horizontalLayout_80.setSpacing(0)
        self.horizontalLayout_80.setObjectName(u"horizontalLayout_80")
        self.horizontalLayout_80.setContentsMargins(0, 0, 0, 0)
        self.label_4 = QLabel(self.frame_20)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(70, 70))
        self.label_4.setMaximumSize(QSize(70, 70))
        self.label_4.setPixmap(QPixmap(u":/images/resources/images/scan.png"))
        self.label_4.setScaledContents(True)

        self.horizontalLayout_80.addWidget(self.label_4)


        self.horizontalLayout_74.addWidget(self.frame_20)


        self.horizontalLayout_68.addWidget(self.widget_37)


        self.verticalLayout_8.addWidget(self.widget_24)

        self.widget_25 = QWidget(self.widget_17)
        self.widget_25.setObjectName(u"widget_25")
        self.widget_25.setMinimumSize(QSize(0, 50))
        self.widget_25.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_56 = QHBoxLayout(self.widget_25)
        self.horizontalLayout_56.setSpacing(0)
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.horizontalLayout_56.setContentsMargins(0, 0, 0, 0)
        self.frame_14 = QFrame(self.widget_25)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setFrameShape(QFrame.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_62 = QHBoxLayout(self.frame_14)
        self.horizontalLayout_62.setSpacing(0)
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.horizontalLayout_62.setContentsMargins(0, 0, 0, 0)
        self.ScanDirectoryBtn1 = QPushButton(self.frame_14)
        self.ScanDirectoryBtn1.setObjectName(u"ScanDirectoryBtn1")

        self.horizontalLayout_62.addWidget(self.ScanDirectoryBtn1)


        self.horizontalLayout_56.addWidget(self.frame_14)


        self.verticalLayout_8.addWidget(self.widget_25)


        self.horizontalLayout_50.addWidget(self.widget_17)


        self.gridLayout.addWidget(self.block2, 0, 1, 1, 1)

        self.block5 = QWidget(self.featuresRectangles)
        self.block5.setObjectName(u"block5")
        self.block5.setMinimumSize(QSize(310, 175))
        self.block5.setMaximumSize(QSize(310, 175))
        self.horizontalLayout_53 = QHBoxLayout(self.block5)
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.widget_20 = QWidget(self.block5)
        self.widget_20.setObjectName(u"widget_20")
        self.verticalLayout_11 = QVBoxLayout(self.widget_20)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.widget_30 = QWidget(self.widget_20)
        self.widget_30.setObjectName(u"widget_30")
        sizePolicy.setHeightForWidth(self.widget_30.sizePolicy().hasHeightForWidth())
        self.widget_30.setSizePolicy(sizePolicy)
        self.horizontalLayout_71 = QHBoxLayout(self.widget_30)
        self.horizontalLayout_71.setSpacing(0)
        self.horizontalLayout_71.setObjectName(u"horizontalLayout_71")
        self.horizontalLayout_71.setContentsMargins(0, 0, 0, 0)
        self.widget_42 = QWidget(self.widget_30)
        self.widget_42.setObjectName(u"widget_42")
        sizePolicy2.setHeightForWidth(self.widget_42.sizePolicy().hasHeightForWidth())
        self.widget_42.setSizePolicy(sizePolicy2)
        self.verticalLayout_17 = QVBoxLayout(self.widget_42)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.widget_54 = QWidget(self.widget_42)
        self.widget_54.setObjectName(u"widget_54")
        self.horizontalLayout_89 = QHBoxLayout(self.widget_54)
        self.horizontalLayout_89.setSpacing(0)
        self.horizontalLayout_89.setObjectName(u"horizontalLayout_89")
        self.horizontalLayout_89.setContentsMargins(0, 0, 0, 0)
        self.frame_33 = QFrame(self.widget_54)
        self.frame_33.setObjectName(u"frame_33")
        self.frame_33.setFrameShape(QFrame.StyledPanel)
        self.frame_33.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_101 = QHBoxLayout(self.frame_33)
        self.horizontalLayout_101.setSpacing(0)
        self.horizontalLayout_101.setObjectName(u"horizontalLayout_101")
        self.horizontalLayout_101.setContentsMargins(0, 0, 0, 0)
        self.label_13 = QLabel(self.frame_33)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_101.addWidget(self.label_13)


        self.horizontalLayout_89.addWidget(self.frame_33)


        self.verticalLayout_17.addWidget(self.widget_54)

        self.widget_55 = QWidget(self.widget_42)
        self.widget_55.setObjectName(u"widget_55")
        self.horizontalLayout_92 = QHBoxLayout(self.widget_55)
        self.horizontalLayout_92.setSpacing(0)
        self.horizontalLayout_92.setObjectName(u"horizontalLayout_92")
        self.horizontalLayout_92.setContentsMargins(0, 0, 0, 0)
        self.frame_34 = QFrame(self.widget_55)
        self.frame_34.setObjectName(u"frame_34")
        self.frame_34.setFrameShape(QFrame.StyledPanel)
        self.frame_34.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_107 = QHBoxLayout(self.frame_34)
        self.horizontalLayout_107.setSpacing(0)
        self.horizontalLayout_107.setObjectName(u"horizontalLayout_107")
        self.horizontalLayout_107.setContentsMargins(0, 0, 0, 0)
        self.label_19 = QLabel(self.frame_34)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_107.addWidget(self.label_19)


        self.horizontalLayout_92.addWidget(self.frame_34)


        self.verticalLayout_17.addWidget(self.widget_55)


        self.horizontalLayout_71.addWidget(self.widget_42)

        self.widget_43 = QWidget(self.widget_30)
        self.widget_43.setObjectName(u"widget_43")
        self.widget_43.setMinimumSize(QSize(100, 0))
        self.widget_43.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_77 = QHBoxLayout(self.widget_43)
        self.horizontalLayout_77.setSpacing(0)
        self.horizontalLayout_77.setObjectName(u"horizontalLayout_77")
        self.horizontalLayout_77.setContentsMargins(0, 0, 0, 0)
        self.frame_23 = QFrame(self.widget_43)
        self.frame_23.setObjectName(u"frame_23")
        self.frame_23.setFrameShape(QFrame.StyledPanel)
        self.frame_23.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_83 = QHBoxLayout(self.frame_23)
        self.horizontalLayout_83.setSpacing(0)
        self.horizontalLayout_83.setObjectName(u"horizontalLayout_83")
        self.horizontalLayout_83.setContentsMargins(0, 0, 0, 0)
        self.label_7 = QLabel(self.frame_23)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMinimumSize(QSize(70, 60))
        self.label_7.setMaximumSize(QSize(70, 60))
        self.label_7.setPixmap(QPixmap(u":/images/resources/images/ramBooster.png"))
        self.label_7.setScaledContents(True)

        self.horizontalLayout_83.addWidget(self.label_7)


        self.horizontalLayout_77.addWidget(self.frame_23)


        self.horizontalLayout_71.addWidget(self.widget_43)


        self.verticalLayout_11.addWidget(self.widget_30)

        self.widget_31 = QWidget(self.widget_20)
        self.widget_31.setObjectName(u"widget_31")
        self.widget_31.setMinimumSize(QSize(0, 50))
        self.widget_31.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_59 = QHBoxLayout(self.widget_31)
        self.horizontalLayout_59.setSpacing(0)
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.horizontalLayout_59.setContentsMargins(0, 0, 0, 0)
        self.frame_17 = QFrame(self.widget_31)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setFrameShape(QFrame.StyledPanel)
        self.frame_17.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_65 = QHBoxLayout(self.frame_17)
        self.horizontalLayout_65.setSpacing(0)
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.horizontalLayout_65.setContentsMargins(0, 0, 0, 0)
        self.RamBoostBtn1 = QPushButton(self.frame_17)
        self.RamBoostBtn1.setObjectName(u"RamBoostBtn1")

        self.horizontalLayout_65.addWidget(self.RamBoostBtn1)


        self.horizontalLayout_59.addWidget(self.frame_17)


        self.verticalLayout_11.addWidget(self.widget_31)


        self.horizontalLayout_53.addWidget(self.widget_20)


        self.gridLayout.addWidget(self.block5, 1, 1, 1, 1)

        self.block1 = QWidget(self.featuresRectangles)
        self.block1.setObjectName(u"block1")
        self.block1.setMinimumSize(QSize(310, 175))
        self.block1.setMaximumSize(QSize(310, 175))
        self.horizontalLayout_49 = QHBoxLayout(self.block1)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.widget_4 = QWidget(self.block1)
        self.widget_4.setObjectName(u"widget_4")
        self.verticalLayout_7 = QVBoxLayout(self.widget_4)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.widget_22 = QWidget(self.widget_4)
        self.widget_22.setObjectName(u"widget_22")
        sizePolicy.setHeightForWidth(self.widget_22.sizePolicy().hasHeightForWidth())
        self.widget_22.setSizePolicy(sizePolicy)
        self.horizontalLayout_67 = QHBoxLayout(self.widget_22)
        self.horizontalLayout_67.setSpacing(0)
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.horizontalLayout_67.setContentsMargins(0, 0, 0, 0)
        self.widget_34 = QWidget(self.widget_22)
        self.widget_34.setObjectName(u"widget_34")
        sizePolicy2.setHeightForWidth(self.widget_34.sizePolicy().hasHeightForWidth())
        self.widget_34.setSizePolicy(sizePolicy2)
        self.verticalLayout_13 = QVBoxLayout(self.widget_34)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.widget_46 = QWidget(self.widget_34)
        self.widget_46.setObjectName(u"widget_46")
        self.horizontalLayout_85 = QHBoxLayout(self.widget_46)
        self.horizontalLayout_85.setSpacing(0)
        self.horizontalLayout_85.setObjectName(u"horizontalLayout_85")
        self.horizontalLayout_85.setContentsMargins(0, 0, 0, 0)
        self.frame_25 = QFrame(self.widget_46)
        self.frame_25.setObjectName(u"frame_25")
        self.frame_25.setFrameShape(QFrame.StyledPanel)
        self.frame_25.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_97 = QHBoxLayout(self.frame_25)
        self.horizontalLayout_97.setSpacing(0)
        self.horizontalLayout_97.setObjectName(u"horizontalLayout_97")
        self.horizontalLayout_97.setContentsMargins(0, 0, 0, 0)
        self.label_9 = QLabel(self.frame_25)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_97.addWidget(self.label_9)


        self.horizontalLayout_85.addWidget(self.frame_25)


        self.verticalLayout_13.addWidget(self.widget_46)

        self.widget_47 = QWidget(self.widget_34)
        self.widget_47.setObjectName(u"widget_47")
        self.horizontalLayout_94 = QHBoxLayout(self.widget_47)
        self.horizontalLayout_94.setSpacing(0)
        self.horizontalLayout_94.setObjectName(u"horizontalLayout_94")
        self.horizontalLayout_94.setContentsMargins(0, 0, 0, 0)
        self.frame_26 = QFrame(self.widget_47)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setFrameShape(QFrame.StyledPanel)
        self.frame_26.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_103 = QHBoxLayout(self.frame_26)
        self.horizontalLayout_103.setSpacing(0)
        self.horizontalLayout_103.setObjectName(u"horizontalLayout_103")
        self.horizontalLayout_103.setContentsMargins(0, 0, 0, 0)
        self.label_15 = QLabel(self.frame_26)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_103.addWidget(self.label_15)


        self.horizontalLayout_94.addWidget(self.frame_26)


        self.verticalLayout_13.addWidget(self.widget_47)


        self.horizontalLayout_67.addWidget(self.widget_34)

        self.widget_35 = QWidget(self.widget_22)
        self.widget_35.setObjectName(u"widget_35")
        self.widget_35.setMinimumSize(QSize(100, 0))
        self.widget_35.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_73 = QHBoxLayout(self.widget_35)
        self.horizontalLayout_73.setSpacing(0)
        self.horizontalLayout_73.setObjectName(u"horizontalLayout_73")
        self.horizontalLayout_73.setContentsMargins(0, 0, 0, 0)
        self.frame_19 = QFrame(self.widget_35)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setFrameShape(QFrame.StyledPanel)
        self.frame_19.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_79 = QHBoxLayout(self.frame_19)
        self.horizontalLayout_79.setSpacing(0)
        self.horizontalLayout_79.setObjectName(u"horizontalLayout_79")
        self.horizontalLayout_79.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.frame_19)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(100, 65))
        self.label_3.setMaximumSize(QSize(100, 65))
        self.label_3.setPixmap(QPixmap(u":/images/resources/images/fullSystemScan.png"))
        self.label_3.setScaledContents(True)

        self.horizontalLayout_79.addWidget(self.label_3)


        self.horizontalLayout_73.addWidget(self.frame_19)


        self.horizontalLayout_67.addWidget(self.widget_35)


        self.verticalLayout_7.addWidget(self.widget_22)

        self.widget_23 = QWidget(self.widget_4)
        self.widget_23.setObjectName(u"widget_23")
        self.widget_23.setMinimumSize(QSize(0, 50))
        self.widget_23.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_55 = QHBoxLayout(self.widget_23)
        self.horizontalLayout_55.setSpacing(0)
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.horizontalLayout_55.setContentsMargins(0, 0, 0, 0)
        self.frame_13 = QFrame(self.widget_23)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_61 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_61.setSpacing(0)
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.horizontalLayout_61.setContentsMargins(0, 0, 0, 0)
        self.ScanSystemBtn1 = QPushButton(self.frame_13)
        self.ScanSystemBtn1.setObjectName(u"ScanSystemBtn1")

        self.horizontalLayout_61.addWidget(self.ScanSystemBtn1)


        self.horizontalLayout_55.addWidget(self.frame_13)


        self.verticalLayout_7.addWidget(self.widget_23)


        self.horizontalLayout_49.addWidget(self.widget_4)


        self.gridLayout.addWidget(self.block1, 0, 0, 1, 1)

        self.block4 = QWidget(self.featuresRectangles)
        self.block4.setObjectName(u"block4")
        self.block4.setMinimumSize(QSize(310, 175))
        self.block4.setMaximumSize(QSize(310, 175))
        self.horizontalLayout_52 = QHBoxLayout(self.block4)
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.widget_19 = QWidget(self.block4)
        self.widget_19.setObjectName(u"widget_19")
        self.verticalLayout_10 = QVBoxLayout(self.widget_19)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.widget_28 = QWidget(self.widget_19)
        self.widget_28.setObjectName(u"widget_28")
        sizePolicy.setHeightForWidth(self.widget_28.sizePolicy().hasHeightForWidth())
        self.widget_28.setSizePolicy(sizePolicy)
        self.horizontalLayout_70 = QHBoxLayout(self.widget_28)
        self.horizontalLayout_70.setSpacing(0)
        self.horizontalLayout_70.setObjectName(u"horizontalLayout_70")
        self.horizontalLayout_70.setContentsMargins(0, 0, 0, 0)
        self.widget_40 = QWidget(self.widget_28)
        self.widget_40.setObjectName(u"widget_40")
        sizePolicy2.setHeightForWidth(self.widget_40.sizePolicy().hasHeightForWidth())
        self.widget_40.setSizePolicy(sizePolicy2)
        self.verticalLayout_16 = QVBoxLayout(self.widget_40)
        self.verticalLayout_16.setSpacing(0)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.widget_52 = QWidget(self.widget_40)
        self.widget_52.setObjectName(u"widget_52")
        self.horizontalLayout_88 = QHBoxLayout(self.widget_52)
        self.horizontalLayout_88.setSpacing(0)
        self.horizontalLayout_88.setObjectName(u"horizontalLayout_88")
        self.horizontalLayout_88.setContentsMargins(0, 0, 0, 0)
        self.frame_31 = QFrame(self.widget_52)
        self.frame_31.setObjectName(u"frame_31")
        self.frame_31.setFrameShape(QFrame.StyledPanel)
        self.frame_31.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_100 = QHBoxLayout(self.frame_31)
        self.horizontalLayout_100.setSpacing(0)
        self.horizontalLayout_100.setObjectName(u"horizontalLayout_100")
        self.horizontalLayout_100.setContentsMargins(0, 0, 0, 0)
        self.label_12 = QLabel(self.frame_31)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_100.addWidget(self.label_12)


        self.horizontalLayout_88.addWidget(self.frame_31)


        self.verticalLayout_16.addWidget(self.widget_52)

        self.widget_53 = QWidget(self.widget_40)
        self.widget_53.setObjectName(u"widget_53")
        self.horizontalLayout_91 = QHBoxLayout(self.widget_53)
        self.horizontalLayout_91.setSpacing(0)
        self.horizontalLayout_91.setObjectName(u"horizontalLayout_91")
        self.horizontalLayout_91.setContentsMargins(0, 0, 0, 0)
        self.frame_32 = QFrame(self.widget_53)
        self.frame_32.setObjectName(u"frame_32")
        self.frame_32.setFrameShape(QFrame.StyledPanel)
        self.frame_32.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_106 = QHBoxLayout(self.frame_32)
        self.horizontalLayout_106.setSpacing(0)
        self.horizontalLayout_106.setObjectName(u"horizontalLayout_106")
        self.horizontalLayout_106.setContentsMargins(0, 0, 0, 0)
        self.label_18 = QLabel(self.frame_32)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setWordWrap(True)

        self.horizontalLayout_106.addWidget(self.label_18)


        self.horizontalLayout_91.addWidget(self.frame_32)


        self.verticalLayout_16.addWidget(self.widget_53)


        self.horizontalLayout_70.addWidget(self.widget_40)

        self.widget_41 = QWidget(self.widget_28)
        self.widget_41.setObjectName(u"widget_41")
        self.widget_41.setMinimumSize(QSize(100, 0))
        self.widget_41.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_76 = QHBoxLayout(self.widget_41)
        self.horizontalLayout_76.setSpacing(0)
        self.horizontalLayout_76.setObjectName(u"horizontalLayout_76")
        self.horizontalLayout_76.setContentsMargins(0, 0, 0, 0)
        self.frame_22 = QFrame(self.widget_41)
        self.frame_22.setObjectName(u"frame_22")
        self.frame_22.setFrameShape(QFrame.StyledPanel)
        self.frame_22.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_82 = QHBoxLayout(self.frame_22)
        self.horizontalLayout_82.setSpacing(0)
        self.horizontalLayout_82.setObjectName(u"horizontalLayout_82")
        self.horizontalLayout_82.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.frame_22)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(65, 65))
        self.label_6.setPixmap(QPixmap(u":/images/resources/images/trash.png"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout_82.addWidget(self.label_6)


        self.horizontalLayout_76.addWidget(self.frame_22)


        self.horizontalLayout_70.addWidget(self.widget_41)


        self.verticalLayout_10.addWidget(self.widget_28)

        self.widget_29 = QWidget(self.widget_19)
        self.widget_29.setObjectName(u"widget_29")
        self.widget_29.setMinimumSize(QSize(0, 50))
        self.widget_29.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_58 = QHBoxLayout(self.widget_29)
        self.horizontalLayout_58.setSpacing(0)
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.horizontalLayout_58.setContentsMargins(0, 0, 0, 0)
        self.frame_16 = QFrame(self.widget_29)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setFrameShape(QFrame.StyledPanel)
        self.frame_16.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_64 = QHBoxLayout(self.frame_16)
        self.horizontalLayout_64.setSpacing(0)
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.horizontalLayout_64.setContentsMargins(0, 0, 0, 0)
        self.JunkFileBtn1 = QPushButton(self.frame_16)
        self.JunkFileBtn1.setObjectName(u"JunkFileBtn1")

        self.horizontalLayout_64.addWidget(self.JunkFileBtn1)


        self.horizontalLayout_58.addWidget(self.frame_16)


        self.verticalLayout_10.addWidget(self.widget_29)


        self.horizontalLayout_52.addWidget(self.widget_19)


        self.gridLayout.addWidget(self.block4, 1, 0, 1, 1)

        self.block3 = QWidget(self.featuresRectangles)
        self.block3.setObjectName(u"block3")
        self.block3.setMinimumSize(QSize(310, 175))
        self.block3.setMaximumSize(QSize(310, 175))
        self.horizontalLayout_51 = QHBoxLayout(self.block3)
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.widget_18 = QWidget(self.block3)
        self.widget_18.setObjectName(u"widget_18")
        self.verticalLayout_9 = QVBoxLayout(self.widget_18)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.widget_26 = QWidget(self.widget_18)
        self.widget_26.setObjectName(u"widget_26")
        sizePolicy.setHeightForWidth(self.widget_26.sizePolicy().hasHeightForWidth())
        self.widget_26.setSizePolicy(sizePolicy)
        self.horizontalLayout_69 = QHBoxLayout(self.widget_26)
        self.horizontalLayout_69.setSpacing(0)
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.horizontalLayout_69.setContentsMargins(0, 0, 0, 0)
        self.widget_38 = QWidget(self.widget_26)
        self.widget_38.setObjectName(u"widget_38")
        sizePolicy2.setHeightForWidth(self.widget_38.sizePolicy().hasHeightForWidth())
        self.widget_38.setSizePolicy(sizePolicy2)
        self.verticalLayout_15 = QVBoxLayout(self.widget_38)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.widget_50 = QWidget(self.widget_38)
        self.widget_50.setObjectName(u"widget_50")
        self.horizontalLayout_87 = QHBoxLayout(self.widget_50)
        self.horizontalLayout_87.setSpacing(0)
        self.horizontalLayout_87.setObjectName(u"horizontalLayout_87")
        self.horizontalLayout_87.setContentsMargins(0, 0, 0, 0)
        self.frame_29 = QFrame(self.widget_50)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setFrameShape(QFrame.StyledPanel)
        self.frame_29.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_99 = QHBoxLayout(self.frame_29)
        self.horizontalLayout_99.setSpacing(0)
        self.horizontalLayout_99.setObjectName(u"horizontalLayout_99")
        self.horizontalLayout_99.setContentsMargins(0, 0, 0, 0)
        self.label_11 = QLabel(self.frame_29)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_99.addWidget(self.label_11)


        self.horizontalLayout_87.addWidget(self.frame_29)


        self.verticalLayout_15.addWidget(self.widget_50)

        self.widget_51 = QWidget(self.widget_38)
        self.widget_51.setObjectName(u"widget_51")
        self.horizontalLayout_96 = QHBoxLayout(self.widget_51)
        self.horizontalLayout_96.setSpacing(0)
        self.horizontalLayout_96.setObjectName(u"horizontalLayout_96")
        self.horizontalLayout_96.setContentsMargins(0, 0, 0, 0)
        self.frame_30 = QFrame(self.widget_51)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setFrameShape(QFrame.StyledPanel)
        self.frame_30.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_105 = QHBoxLayout(self.frame_30)
        self.horizontalLayout_105.setObjectName(u"horizontalLayout_105")
        self.horizontalLayout_105.setContentsMargins(0, 0, -1, -1)
        self.label_17 = QLabel(self.frame_30)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_105.addWidget(self.label_17)


        self.horizontalLayout_96.addWidget(self.frame_30)


        self.verticalLayout_15.addWidget(self.widget_51)


        self.horizontalLayout_69.addWidget(self.widget_38)

        self.widget_39 = QWidget(self.widget_26)
        self.widget_39.setObjectName(u"widget_39")
        self.widget_39.setMinimumSize(QSize(100, 0))
        self.widget_39.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_75 = QHBoxLayout(self.widget_39)
        self.horizontalLayout_75.setSpacing(0)
        self.horizontalLayout_75.setObjectName(u"horizontalLayout_75")
        self.horizontalLayout_75.setContentsMargins(0, 0, 0, 0)
        self.frame_21 = QFrame(self.widget_39)
        self.frame_21.setObjectName(u"frame_21")
        self.frame_21.setFrameShape(QFrame.StyledPanel)
        self.frame_21.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_81 = QHBoxLayout(self.frame_21)
        self.horizontalLayout_81.setSpacing(0)
        self.horizontalLayout_81.setObjectName(u"horizontalLayout_81")
        self.horizontalLayout_81.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.frame_21)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(65, 65))
        self.label_5.setMaximumSize(QSize(65, 65))
        self.label_5.setPixmap(QPixmap(u":/images/resources/images/file.png"))
        self.label_5.setScaledContents(True)

        self.horizontalLayout_81.addWidget(self.label_5)


        self.horizontalLayout_75.addWidget(self.frame_21)


        self.horizontalLayout_69.addWidget(self.widget_39)


        self.verticalLayout_9.addWidget(self.widget_26)

        self.widget_27 = QWidget(self.widget_18)
        self.widget_27.setObjectName(u"widget_27")
        self.widget_27.setMinimumSize(QSize(0, 50))
        self.widget_27.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_57 = QHBoxLayout(self.widget_27)
        self.horizontalLayout_57.setSpacing(0)
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.horizontalLayout_57.setContentsMargins(0, 0, 0, 0)
        self.frame_15 = QFrame(self.widget_27)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setFrameShape(QFrame.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_63 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_63.setSpacing(0)
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.horizontalLayout_63.setContentsMargins(0, 0, 0, 0)
        self.ScanFileBtn1 = QPushButton(self.frame_15)
        self.ScanFileBtn1.setObjectName(u"ScanFileBtn1")

        self.horizontalLayout_63.addWidget(self.ScanFileBtn1)


        self.horizontalLayout_57.addWidget(self.frame_15)


        self.verticalLayout_9.addWidget(self.widget_27)


        self.horizontalLayout_51.addWidget(self.widget_18)


        self.gridLayout.addWidget(self.block3, 0, 2, 1, 1)


        self.horizontalLayout_48.addWidget(self.featuresRectangles)


        self.verticalLayout_4.addWidget(self.lowerContent, 0, Qt.AlignTop)


        self.horizontalLayout_29.addWidget(self.widget)


        self.horizontalLayout_28.addWidget(self.centerContent, 0, Qt.AlignTop)


        self.horizontalLayout_27.addWidget(self.HomePageSubContainer, 0, Qt.AlignTop)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.horizontalLayout_26.addWidget(self.scrollArea)

        self.stackedWidget.addWidget(self.HomePage)
        self.ScanFullSystemPage = QWidget()
        self.ScanFullSystemPage.setObjectName(u"ScanFullSystemPage")
        self.horizontalLayout_109 = QHBoxLayout(self.ScanFullSystemPage)
        self.horizontalLayout_109.setSpacing(0)
        self.horizontalLayout_109.setObjectName(u"horizontalLayout_109")
        self.horizontalLayout_109.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_2 = QScrollArea(self.ScanFullSystemPage)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 950, 1000))
        self.horizontalLayout_110 = QHBoxLayout(self.scrollAreaWidgetContents_2)
        self.horizontalLayout_110.setSpacing(0)
        self.horizontalLayout_110.setObjectName(u"horizontalLayout_110")
        self.horizontalLayout_110.setContentsMargins(0, 0, 0, 0)
        self.ScanFullSystemPageSubContainer = QWidget(self.scrollAreaWidgetContents_2)
        self.ScanFullSystemPageSubContainer.setObjectName(u"ScanFullSystemPageSubContainer")
        self.horizontalLayout_111 = QHBoxLayout(self.ScanFullSystemPageSubContainer)
        self.horizontalLayout_111.setSpacing(0)
        self.horizontalLayout_111.setObjectName(u"horizontalLayout_111")
        self.horizontalLayout_111.setContentsMargins(0, 0, 0, 0)
        self.centerContent2 = QWidget(self.ScanFullSystemPageSubContainer)
        self.centerContent2.setObjectName(u"centerContent2")
        self.centerContent2.setMinimumSize(QSize(950, 1000))
        self.centerContent2.setMaximumSize(QSize(950, 16777215))
        self.horizontalLayout_112 = QHBoxLayout(self.centerContent2)
        self.horizontalLayout_112.setSpacing(0)
        self.horizontalLayout_112.setObjectName(u"horizontalLayout_112")
        self.horizontalLayout_112.setContentsMargins(0, 50, 0, 0)
        self.widget_58 = QWidget(self.centerContent2)
        self.widget_58.setObjectName(u"widget_58")
        self.widget_58.setMinimumSize(QSize(0, 700))
        self.widget_58.setMaximumSize(QSize(16777215, 700))
        self.horizontalLayout_113 = QHBoxLayout(self.widget_58)
        self.horizontalLayout_113.setSpacing(0)
        self.horizontalLayout_113.setObjectName(u"horizontalLayout_113")
        self.horizontalLayout_113.setContentsMargins(0, 0, 0, 0)
        self.widget_59 = QWidget(self.widget_58)
        self.widget_59.setObjectName(u"widget_59")
        self.horizontalLayout_122 = QHBoxLayout(self.widget_59)
        self.horizontalLayout_122.setObjectName(u"horizontalLayout_122")
        self.left1 = QWidget(self.widget_59)
        self.left1.setObjectName(u"left1")
        self.left1.setMinimumSize(QSize(453, 0))
        self.left1.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_24 = QVBoxLayout(self.left1)
        self.verticalLayout_24.setSpacing(0)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_2 = QStackedWidget(self.left1)
        self.stackedWidget_2.setObjectName(u"stackedWidget_2")
        self.scanningProcessPage1 = QWidget()
        self.scanningProcessPage1.setObjectName(u"scanningProcessPage1")
        self.horizontalLayout_248 = QHBoxLayout(self.scanningProcessPage1)
        self.horizontalLayout_248.setObjectName(u"horizontalLayout_248")
        self.widget_76 = QWidget(self.scanningProcessPage1)
        self.widget_76.setObjectName(u"widget_76")
        self.widget_76.setMinimumSize(QSize(0, 650))
        self.verticalLayout_25 = QVBoxLayout(self.widget_76)
        self.verticalLayout_25.setSpacing(0)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalLayout_25.setContentsMargins(0, 0, 0, 0)
        self.widget_77 = QWidget(self.widget_76)
        self.widget_77.setObjectName(u"widget_77")
        self.horizontalLayout_129 = QHBoxLayout(self.widget_77)
        self.horizontalLayout_129.setSpacing(0)
        self.horizontalLayout_129.setObjectName(u"horizontalLayout_129")
        self.horizontalLayout_129.setContentsMargins(0, 0, 0, 0)
        self.frame_40 = QFrame(self.widget_77)
        self.frame_40.setObjectName(u"frame_40")
        self.frame_40.setFrameShape(QFrame.StyledPanel)
        self.frame_40.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_115 = QHBoxLayout(self.frame_40)
        self.horizontalLayout_115.setObjectName(u"horizontalLayout_115")
        self.circle1 = QFrame(self.frame_40)
        self.circle1.setObjectName(u"circle1")
        self.circle1.setMinimumSize(QSize(150, 150))
        self.circle1.setMaximumSize(QSize(150, 150))
        self.circle1.setFrameShape(QFrame.StyledPanel)
        self.circle1.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_116 = QHBoxLayout(self.circle1)
        self.horizontalLayout_116.setObjectName(u"horizontalLayout_116")
        self.percent1 = QLabel(self.circle1)
        self.percent1.setObjectName(u"percent1")
        self.percent1.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_116.addWidget(self.percent1)


        self.horizontalLayout_115.addWidget(self.circle1)


        self.horizontalLayout_129.addWidget(self.frame_40)


        self.verticalLayout_25.addWidget(self.widget_77)

        self.data1 = QWidget(self.widget_76)
        self.data1.setObjectName(u"data1")
        self.verticalLayout_20 = QVBoxLayout(self.data1)
        self.verticalLayout_20.setSpacing(0)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(30, 0, 30, 0)
        self.widget_63 = QWidget(self.data1)
        self.widget_63.setObjectName(u"widget_63")
        self.horizontalLayout_117 = QHBoxLayout(self.widget_63)
        self.horizontalLayout_117.setSpacing(0)
        self.horizontalLayout_117.setObjectName(u"horizontalLayout_117")
        self.horizontalLayout_117.setContentsMargins(0, 0, 0, 0)
        self.widget_64 = QWidget(self.widget_63)
        self.widget_64.setObjectName(u"widget_64")
        self.verticalLayout_26 = QVBoxLayout(self.widget_64)
        self.verticalLayout_26.setSpacing(0)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.widget_66 = QWidget(self.widget_64)
        self.widget_66.setObjectName(u"widget_66")
        self.horizontalLayout_130 = QHBoxLayout(self.widget_66)
        self.horizontalLayout_130.setObjectName(u"horizontalLayout_130")
        self.label_21 = QLabel(self.widget_66)
        self.label_21.setObjectName(u"label_21")

        self.horizontalLayout_130.addWidget(self.label_21)


        self.verticalLayout_26.addWidget(self.widget_66)

        self.widget_78 = QWidget(self.widget_64)
        self.widget_78.setObjectName(u"widget_78")
        self.horizontalLayout_131 = QHBoxLayout(self.widget_78)
        self.horizontalLayout_131.setObjectName(u"horizontalLayout_131")
        self.label_23 = QLabel(self.widget_78)
        self.label_23.setObjectName(u"label_23")

        self.horizontalLayout_131.addWidget(self.label_23)


        self.verticalLayout_26.addWidget(self.widget_78)

        self.widget_67 = QWidget(self.widget_64)
        self.widget_67.setObjectName(u"widget_67")
        self.horizontalLayout_132 = QHBoxLayout(self.widget_67)
        self.horizontalLayout_132.setObjectName(u"horizontalLayout_132")
        self.label_24 = QLabel(self.widget_67)
        self.label_24.setObjectName(u"label_24")

        self.horizontalLayout_132.addWidget(self.label_24)


        self.verticalLayout_26.addWidget(self.widget_67)


        self.horizontalLayout_117.addWidget(self.widget_64)

        self.widget_65 = QWidget(self.widget_63)
        self.widget_65.setObjectName(u"widget_65")
        self.verticalLayout_27 = QVBoxLayout(self.widget_65)
        self.verticalLayout_27.setSpacing(0)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.widget_79 = QWidget(self.widget_65)
        self.widget_79.setObjectName(u"widget_79")
        self.horizontalLayout_133 = QHBoxLayout(self.widget_79)
        self.horizontalLayout_133.setObjectName(u"horizontalLayout_133")
        self.label_25 = QLabel(self.widget_79)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_133.addWidget(self.label_25)


        self.verticalLayout_27.addWidget(self.widget_79)

        self.widget_80 = QWidget(self.widget_65)
        self.widget_80.setObjectName(u"widget_80")
        self.horizontalLayout_134 = QHBoxLayout(self.widget_80)
        self.horizontalLayout_134.setObjectName(u"horizontalLayout_134")
        self.label_26 = QLabel(self.widget_80)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_134.addWidget(self.label_26)


        self.verticalLayout_27.addWidget(self.widget_80)

        self.widget_81 = QWidget(self.widget_65)
        self.widget_81.setObjectName(u"widget_81")
        self.horizontalLayout_135 = QHBoxLayout(self.widget_81)
        self.horizontalLayout_135.setObjectName(u"horizontalLayout_135")
        self.label_27 = QLabel(self.widget_81)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_135.addWidget(self.label_27)


        self.verticalLayout_27.addWidget(self.widget_81)


        self.horizontalLayout_117.addWidget(self.widget_65)


        self.verticalLayout_20.addWidget(self.widget_63)


        self.verticalLayout_25.addWidget(self.data1)

        self.widget_82 = QWidget(self.widget_76)
        self.widget_82.setObjectName(u"widget_82")
        self.verticalLayout_28 = QVBoxLayout(self.widget_82)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.frame_41 = QFrame(self.widget_82)
        self.frame_41.setObjectName(u"frame_41")
        self.frame_41.setFrameShape(QFrame.StyledPanel)
        self.frame_41.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_136 = QHBoxLayout(self.frame_41)
        self.horizontalLayout_136.setObjectName(u"horizontalLayout_136")
        self.pauseScan1 = QPushButton(self.frame_41)
        self.pauseScan1.setObjectName(u"pauseScan1")
        icon13 = QIcon()
        icon13.addFile(u":/feather/resources/feather/pause-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pauseScan1.setIcon(icon13)
        self.pauseScan1.setIconSize(QSize(24, 24))

        self.horizontalLayout_136.addWidget(self.pauseScan1)


        self.verticalLayout_28.addWidget(self.frame_41)

        self.frame_42 = QFrame(self.widget_82)
        self.frame_42.setObjectName(u"frame_42")
        self.frame_42.setFrameShape(QFrame.StyledPanel)
        self.frame_42.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_137 = QHBoxLayout(self.frame_42)
        self.horizontalLayout_137.setObjectName(u"horizontalLayout_137")
        self.endScan1 = QPushButton(self.frame_42)
        self.endScan1.setObjectName(u"endScan1")
        icon14 = QIcon()
        icon14.addFile(u":/feather/resources/feather/stop-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.endScan1.setIcon(icon14)
        self.endScan1.setIconSize(QSize(24, 24))

        self.horizontalLayout_137.addWidget(self.endScan1)


        self.verticalLayout_28.addWidget(self.frame_42)


        self.verticalLayout_25.addWidget(self.widget_82)


        self.horizontalLayout_248.addWidget(self.widget_76)

        self.stackedWidget_2.addWidget(self.scanningProcessPage1)
        self.everythingLooksGood1 = QWidget()
        self.everythingLooksGood1.setObjectName(u"everythingLooksGood1")
        self.horizontalLayout_249 = QHBoxLayout(self.everythingLooksGood1)
        self.horizontalLayout_249.setObjectName(u"horizontalLayout_249")
        self.widget_168 = QWidget(self.everythingLooksGood1)
        self.widget_168.setObjectName(u"widget_168")
        self.verticalLayout_76 = QVBoxLayout(self.widget_168)
        self.verticalLayout_76.setSpacing(0)
        self.verticalLayout_76.setObjectName(u"verticalLayout_76")
        self.verticalLayout_76.setContentsMargins(0, 50, 0, 250)
        self.widget_169 = QWidget(self.widget_168)
        self.widget_169.setObjectName(u"widget_169")
        self.widget_169.setMinimumSize(QSize(0, 200))
        self.widget_169.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_70 = QVBoxLayout(self.widget_169)
        self.verticalLayout_70.setSpacing(0)
        self.verticalLayout_70.setObjectName(u"verticalLayout_70")
        self.verticalLayout_70.setContentsMargins(0, 0, 0, 0)
        self.widget_170 = QWidget(self.widget_169)
        self.widget_170.setObjectName(u"widget_170")
        self.horizontalLayout_252 = QHBoxLayout(self.widget_170)
        self.horizontalLayout_252.setSpacing(0)
        self.horizontalLayout_252.setObjectName(u"horizontalLayout_252")
        self.horizontalLayout_252.setContentsMargins(0, 0, 0, 0)
        self.frame_71 = QFrame(self.widget_170)
        self.frame_71.setObjectName(u"frame_71")
        self.frame_71.setFrameShape(QFrame.StyledPanel)
        self.frame_71.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_253 = QHBoxLayout(self.frame_71)
        self.horizontalLayout_253.setObjectName(u"horizontalLayout_253")
        self.label_60 = QLabel(self.frame_71)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setMinimumSize(QSize(100, 100))
        self.label_60.setMaximumSize(QSize(100, 100))
        self.label_60.setPixmap(QPixmap(u":/images/resources/images/everythingLooksGood1.png"))
        self.label_60.setScaledContents(True)

        self.horizontalLayout_253.addWidget(self.label_60)


        self.horizontalLayout_252.addWidget(self.frame_71)


        self.verticalLayout_70.addWidget(self.widget_170)

        self.widget_171 = QWidget(self.widget_169)
        self.widget_171.setObjectName(u"widget_171")
        self.verticalLayout_71 = QVBoxLayout(self.widget_171)
        self.verticalLayout_71.setSpacing(0)
        self.verticalLayout_71.setObjectName(u"verticalLayout_71")
        self.verticalLayout_71.setContentsMargins(0, 0, 0, 0)
        self.widget_172 = QWidget(self.widget_171)
        self.widget_172.setObjectName(u"widget_172")
        self.horizontalLayout_254 = QHBoxLayout(self.widget_172)
        self.horizontalLayout_254.setSpacing(0)
        self.horizontalLayout_254.setObjectName(u"horizontalLayout_254")
        self.horizontalLayout_254.setContentsMargins(0, 0, 0, 0)
        self.frame_72 = QFrame(self.widget_172)
        self.frame_72.setObjectName(u"frame_72")
        self.frame_72.setFrameShape(QFrame.StyledPanel)
        self.frame_72.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_256 = QHBoxLayout(self.frame_72)
        self.horizontalLayout_256.setSpacing(0)
        self.horizontalLayout_256.setObjectName(u"horizontalLayout_256")
        self.horizontalLayout_256.setContentsMargins(0, 0, 0, 0)
        self.EveryThingLooksGoodLabel1 = QLabel(self.frame_72)
        self.EveryThingLooksGoodLabel1.setObjectName(u"EveryThingLooksGoodLabel1")
        self.EveryThingLooksGoodLabel1.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_256.addWidget(self.EveryThingLooksGoodLabel1)


        self.horizontalLayout_254.addWidget(self.frame_72)


        self.verticalLayout_71.addWidget(self.widget_172)

        self.widget_173 = QWidget(self.widget_171)
        self.widget_173.setObjectName(u"widget_173")
        self.horizontalLayout_255 = QHBoxLayout(self.widget_173)
        self.horizontalLayout_255.setSpacing(0)
        self.horizontalLayout_255.setObjectName(u"horizontalLayout_255")
        self.horizontalLayout_255.setContentsMargins(0, 0, 0, 0)
        self.frame_73 = QFrame(self.widget_173)
        self.frame_73.setObjectName(u"frame_73")
        self.frame_73.setFrameShape(QFrame.StyledPanel)
        self.frame_73.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_257 = QHBoxLayout(self.frame_73)
        self.horizontalLayout_257.setSpacing(0)
        self.horizontalLayout_257.setObjectName(u"horizontalLayout_257")
        self.horizontalLayout_257.setContentsMargins(0, 0, 0, 0)
        self.label_62 = QLabel(self.frame_73)
        self.label_62.setObjectName(u"label_62")
        self.label_62.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_257.addWidget(self.label_62)


        self.horizontalLayout_255.addWidget(self.frame_73)


        self.verticalLayout_71.addWidget(self.widget_173)


        self.verticalLayout_70.addWidget(self.widget_171)


        self.verticalLayout_76.addWidget(self.widget_169, 0, Qt.AlignTop)

        self.widget_183 = QWidget(self.widget_168)
        self.widget_183.setObjectName(u"widget_183")
        sizePolicy.setHeightForWidth(self.widget_183.sizePolicy().hasHeightForWidth())
        self.widget_183.setSizePolicy(sizePolicy)
        self.verticalLayout_77 = QVBoxLayout(self.widget_183)
        self.verticalLayout_77.setSpacing(0)
        self.verticalLayout_77.setObjectName(u"verticalLayout_77")
        self.verticalLayout_77.setContentsMargins(0, 0, 0, 0)
        self.frame_79 = QFrame(self.widget_183)
        self.frame_79.setObjectName(u"frame_79")
        self.frame_79.setFrameShape(QFrame.StyledPanel)
        self.frame_79.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_250 = QHBoxLayout(self.frame_79)
        self.horizontalLayout_250.setObjectName(u"horizontalLayout_250")
        self.pushButton_4 = QPushButton(self.frame_79)
        self.pushButton_4.setObjectName(u"pushButton_4")
        icon15 = QIcon()
        icon15.addFile(u":/feather/resources/feather/arrow-right-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon15)
        self.pushButton_4.setIconSize(QSize(24, 24))

        self.horizontalLayout_250.addWidget(self.pushButton_4)


        self.verticalLayout_77.addWidget(self.frame_79)

        self.frame_80 = QFrame(self.widget_183)
        self.frame_80.setObjectName(u"frame_80")
        self.frame_80.setFrameShape(QFrame.StyledPanel)
        self.frame_80.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_269 = QHBoxLayout(self.frame_80)
        self.horizontalLayout_269.setObjectName(u"horizontalLayout_269")
        self.pushButton_5 = QPushButton(self.frame_80)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setIcon(icon15)
        self.pushButton_5.setIconSize(QSize(24, 24))

        self.horizontalLayout_269.addWidget(self.pushButton_5)


        self.verticalLayout_77.addWidget(self.frame_80)


        self.verticalLayout_76.addWidget(self.widget_183)


        self.horizontalLayout_249.addWidget(self.widget_168)

        self.stackedWidget_2.addWidget(self.everythingLooksGood1)
        self.virusFoundPage1 = QWidget()
        self.virusFoundPage1.setObjectName(u"virusFoundPage1")
        self.horizontalLayout_258 = QHBoxLayout(self.virusFoundPage1)
        self.horizontalLayout_258.setObjectName(u"horizontalLayout_258")
        self.widget_174 = QWidget(self.virusFoundPage1)
        self.widget_174.setObjectName(u"widget_174")
        self.verticalLayout_72 = QVBoxLayout(self.widget_174)
        self.verticalLayout_72.setSpacing(0)
        self.verticalLayout_72.setObjectName(u"verticalLayout_72")
        self.verticalLayout_72.setContentsMargins(0, 50, 0, 250)
        self.widget_175 = QWidget(self.widget_174)
        self.widget_175.setObjectName(u"widget_175")
        self.widget_175.setMinimumSize(QSize(0, 200))
        self.widget_175.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_73 = QVBoxLayout(self.widget_175)
        self.verticalLayout_73.setSpacing(0)
        self.verticalLayout_73.setObjectName(u"verticalLayout_73")
        self.verticalLayout_73.setContentsMargins(0, 0, 0, 0)
        self.widget_177 = QWidget(self.widget_175)
        self.widget_177.setObjectName(u"widget_177")
        self.horizontalLayout_259 = QHBoxLayout(self.widget_177)
        self.horizontalLayout_259.setSpacing(0)
        self.horizontalLayout_259.setObjectName(u"horizontalLayout_259")
        self.horizontalLayout_259.setContentsMargins(0, 0, 0, 0)
        self.frame_74 = QFrame(self.widget_177)
        self.frame_74.setObjectName(u"frame_74")
        self.frame_74.setFrameShape(QFrame.StyledPanel)
        self.frame_74.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_260 = QHBoxLayout(self.frame_74)
        self.horizontalLayout_260.setObjectName(u"horizontalLayout_260")
        self.label_61 = QLabel(self.frame_74)
        self.label_61.setObjectName(u"label_61")
        self.label_61.setMinimumSize(QSize(100, 100))
        self.label_61.setMaximumSize(QSize(100, 100))
        self.label_61.setPixmap(QPixmap(u":/images/resources/images/threatFound.png"))
        self.label_61.setScaledContents(True)

        self.horizontalLayout_260.addWidget(self.label_61)


        self.horizontalLayout_259.addWidget(self.frame_74)


        self.verticalLayout_73.addWidget(self.widget_177)

        self.widget_178 = QWidget(self.widget_175)
        self.widget_178.setObjectName(u"widget_178")
        self.verticalLayout_74 = QVBoxLayout(self.widget_178)
        self.verticalLayout_74.setSpacing(0)
        self.verticalLayout_74.setObjectName(u"verticalLayout_74")
        self.verticalLayout_74.setContentsMargins(0, 0, 0, 0)
        self.widget_179 = QWidget(self.widget_178)
        self.widget_179.setObjectName(u"widget_179")
        self.horizontalLayout_261 = QHBoxLayout(self.widget_179)
        self.horizontalLayout_261.setSpacing(0)
        self.horizontalLayout_261.setObjectName(u"horizontalLayout_261")
        self.horizontalLayout_261.setContentsMargins(0, 0, 0, 0)
        self.frame_75 = QFrame(self.widget_179)
        self.frame_75.setObjectName(u"frame_75")
        self.frame_75.setFrameShape(QFrame.StyledPanel)
        self.frame_75.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_263 = QHBoxLayout(self.frame_75)
        self.horizontalLayout_263.setSpacing(0)
        self.horizontalLayout_263.setObjectName(u"horizontalLayout_263")
        self.horizontalLayout_263.setContentsMargins(0, 0, 0, 0)
        self.DangerLabel1 = QLabel(self.frame_75)
        self.DangerLabel1.setObjectName(u"DangerLabel1")
        self.DangerLabel1.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_263.addWidget(self.DangerLabel1)


        self.horizontalLayout_261.addWidget(self.frame_75)


        self.verticalLayout_74.addWidget(self.widget_179)

        self.widget_180 = QWidget(self.widget_178)
        self.widget_180.setObjectName(u"widget_180")
        self.horizontalLayout_262 = QHBoxLayout(self.widget_180)
        self.horizontalLayout_262.setSpacing(0)
        self.horizontalLayout_262.setObjectName(u"horizontalLayout_262")
        self.horizontalLayout_262.setContentsMargins(0, 0, 0, 0)
        self.frame_76 = QFrame(self.widget_180)
        self.frame_76.setObjectName(u"frame_76")
        self.frame_76.setFrameShape(QFrame.StyledPanel)
        self.frame_76.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_264 = QHBoxLayout(self.frame_76)
        self.horizontalLayout_264.setSpacing(0)
        self.horizontalLayout_264.setObjectName(u"horizontalLayout_264")
        self.horizontalLayout_264.setContentsMargins(0, 0, 0, 0)
        self.label_64 = QLabel(self.frame_76)
        self.label_64.setObjectName(u"label_64")
        self.label_64.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_264.addWidget(self.label_64)


        self.horizontalLayout_262.addWidget(self.frame_76)


        self.verticalLayout_74.addWidget(self.widget_180)


        self.verticalLayout_73.addWidget(self.widget_178)


        self.verticalLayout_72.addWidget(self.widget_175, 0, Qt.AlignTop)

        self.widget_176 = QWidget(self.widget_174)
        self.widget_176.setObjectName(u"widget_176")
        sizePolicy.setHeightForWidth(self.widget_176.sizePolicy().hasHeightForWidth())
        self.widget_176.setSizePolicy(sizePolicy)
        self.verticalLayout_75 = QVBoxLayout(self.widget_176)
        self.verticalLayout_75.setSpacing(0)
        self.verticalLayout_75.setObjectName(u"verticalLayout_75")
        self.verticalLayout_75.setContentsMargins(0, 0, 0, 0)
        self.widget_181 = QWidget(self.widget_176)
        self.widget_181.setObjectName(u"widget_181")
        self.horizontalLayout_265 = QHBoxLayout(self.widget_181)
        self.horizontalLayout_265.setSpacing(0)
        self.horizontalLayout_265.setObjectName(u"horizontalLayout_265")
        self.horizontalLayout_265.setContentsMargins(0, 0, 0, 0)
        self.frame_77 = QFrame(self.widget_181)
        self.frame_77.setObjectName(u"frame_77")
        self.frame_77.setFrameShape(QFrame.StyledPanel)
        self.frame_77.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_267 = QHBoxLayout(self.frame_77)
        self.horizontalLayout_267.setObjectName(u"horizontalLayout_267")
        self.pushButton = QPushButton(self.frame_77)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setIcon(icon8)
        self.pushButton.setIconSize(QSize(24, 24))

        self.horizontalLayout_267.addWidget(self.pushButton)


        self.horizontalLayout_265.addWidget(self.frame_77)


        self.verticalLayout_75.addWidget(self.widget_181)

        self.widget_182 = QWidget(self.widget_176)
        self.widget_182.setObjectName(u"widget_182")
        self.horizontalLayout_266 = QHBoxLayout(self.widget_182)
        self.horizontalLayout_266.setSpacing(0)
        self.horizontalLayout_266.setObjectName(u"horizontalLayout_266")
        self.horizontalLayout_266.setContentsMargins(0, 0, 0, 0)
        self.frame_78 = QFrame(self.widget_182)
        self.frame_78.setObjectName(u"frame_78")
        self.frame_78.setFrameShape(QFrame.StyledPanel)
        self.frame_78.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_268 = QHBoxLayout(self.frame_78)
        self.horizontalLayout_268.setObjectName(u"horizontalLayout_268")
        self.pushButton_3 = QPushButton(self.frame_78)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setIcon(icon15)
        self.pushButton_3.setIconSize(QSize(24, 24))

        self.horizontalLayout_268.addWidget(self.pushButton_3)


        self.horizontalLayout_266.addWidget(self.frame_78)


        self.verticalLayout_75.addWidget(self.widget_182)


        self.verticalLayout_72.addWidget(self.widget_176)


        self.horizontalLayout_258.addWidget(self.widget_174)

        self.stackedWidget_2.addWidget(self.virusFoundPage1)

        self.verticalLayout_24.addWidget(self.stackedWidget_2)


        self.horizontalLayout_122.addWidget(self.left1)


        self.horizontalLayout_113.addWidget(self.widget_59)

        self.widget_60 = QWidget(self.widget_58)
        self.widget_60.setObjectName(u"widget_60")
        self.horizontalLayout_123 = QHBoxLayout(self.widget_60)
        self.horizontalLayout_123.setObjectName(u"horizontalLayout_123")
        self.right1 = QWidget(self.widget_60)
        self.right1.setObjectName(u"right1")
        self.right1.setMinimumSize(QSize(453, 0))
        self.right1.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_19 = QVBoxLayout(self.right1)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.widget_61 = QWidget(self.right1)
        self.widget_61.setObjectName(u"widget_61")
        self.widget_61.setMinimumSize(QSize(0, 125))
        self.widget_61.setMaximumSize(QSize(16777215, 125))
        self.verticalLayout_22 = QVBoxLayout(self.widget_61)
        self.verticalLayout_22.setSpacing(11)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(11, 11, 11, 11)
        self.widget_74 = QWidget(self.widget_61)
        self.widget_74.setObjectName(u"widget_74")
        self.horizontalLayout_124 = QHBoxLayout(self.widget_74)
        self.horizontalLayout_124.setSpacing(0)
        self.horizontalLayout_124.setObjectName(u"horizontalLayout_124")
        self.horizontalLayout_124.setContentsMargins(0, 0, 0, 0)
        self.frame_37 = QFrame(self.widget_74)
        self.frame_37.setObjectName(u"frame_37")
        self.frame_37.setFrameShape(QFrame.StyledPanel)
        self.frame_37.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_126 = QHBoxLayout(self.frame_37)
        self.horizontalLayout_126.setSpacing(0)
        self.horizontalLayout_126.setObjectName(u"horizontalLayout_126")
        self.horizontalLayout_126.setContentsMargins(0, 0, 0, 0)
        self.pageHeading1 = QLabel(self.frame_37)
        self.pageHeading1.setObjectName(u"pageHeading1")

        self.horizontalLayout_126.addWidget(self.pageHeading1)


        self.horizontalLayout_124.addWidget(self.frame_37)


        self.verticalLayout_22.addWidget(self.widget_74)

        self.widget_75 = QWidget(self.widget_61)
        self.widget_75.setObjectName(u"widget_75")
        self.horizontalLayout_125 = QHBoxLayout(self.widget_75)
        self.horizontalLayout_125.setSpacing(0)
        self.horizontalLayout_125.setObjectName(u"horizontalLayout_125")
        self.horizontalLayout_125.setContentsMargins(0, 0, 0, 0)
        self.frame_38 = QFrame(self.widget_75)
        self.frame_38.setObjectName(u"frame_38")
        self.frame_38.setFrameShape(QFrame.StyledPanel)
        self.frame_38.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_127 = QHBoxLayout(self.frame_38)
        self.horizontalLayout_127.setSpacing(0)
        self.horizontalLayout_127.setObjectName(u"horizontalLayout_127")
        self.horizontalLayout_127.setContentsMargins(0, 0, 0, 0)
        self.label_22 = QLabel(self.frame_38)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setStyleSheet(u"")
        self.label_22.setWordWrap(True)

        self.horizontalLayout_127.addWidget(self.label_22)


        self.horizontalLayout_125.addWidget(self.frame_38)


        self.verticalLayout_22.addWidget(self.widget_75)


        self.verticalLayout_19.addWidget(self.widget_61)

        self.widget_62 = QWidget(self.right1)
        self.widget_62.setObjectName(u"widget_62")
        self.widget_62.setMinimumSize(QSize(0, 70))
        self.widget_62.setMaximumSize(QSize(16777215, 70))
        self.verticalLayout_23 = QVBoxLayout(self.widget_62)
        self.verticalLayout_23.setSpacing(0)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(11, 0, 11, 0)
        self.frame_39 = QFrame(self.widget_62)
        self.frame_39.setObjectName(u"frame_39")
        self.frame_39.setFrameShape(QFrame.StyledPanel)
        self.frame_39.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_128 = QHBoxLayout(self.frame_39)
        self.horizontalLayout_128.setObjectName(u"horizontalLayout_128")
        self.scanPage1 = QPushButton(self.frame_39)
        self.scanPage1.setObjectName(u"scanPage1")
        self.scanPage1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_128.addWidget(self.scanPage1)


        self.verticalLayout_23.addWidget(self.frame_39)


        self.verticalLayout_19.addWidget(self.widget_62)

        self.widget_73 = QWidget(self.right1)
        self.widget_73.setObjectName(u"widget_73")

        self.verticalLayout_19.addWidget(self.widget_73)


        self.horizontalLayout_123.addWidget(self.right1)


        self.horizontalLayout_113.addWidget(self.widget_60)


        self.horizontalLayout_112.addWidget(self.widget_58, 0, Qt.AlignTop)


        self.horizontalLayout_111.addWidget(self.centerContent2)


        self.horizontalLayout_110.addWidget(self.ScanFullSystemPageSubContainer)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.horizontalLayout_109.addWidget(self.scrollArea_2)

        self.stackedWidget.addWidget(self.ScanFullSystemPage)
        self.ScanDirectoryPage = QWidget()
        self.ScanDirectoryPage.setObjectName(u"ScanDirectoryPage")
        self.horizontalLayout_114 = QHBoxLayout(self.ScanDirectoryPage)
        self.horizontalLayout_114.setSpacing(0)
        self.horizontalLayout_114.setObjectName(u"horizontalLayout_114")
        self.horizontalLayout_114.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_3 = QScrollArea(self.ScanDirectoryPage)
        self.scrollArea_3.setObjectName(u"scrollArea_3")
        self.scrollArea_3.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 950, 1000))
        self.horizontalLayout_156 = QHBoxLayout(self.scrollAreaWidgetContents_3)
        self.horizontalLayout_156.setSpacing(0)
        self.horizontalLayout_156.setObjectName(u"horizontalLayout_156")
        self.horizontalLayout_156.setContentsMargins(0, 0, 0, 0)
        self.ScanDirectoryPageSubContainer = QWidget(self.scrollAreaWidgetContents_3)
        self.ScanDirectoryPageSubContainer.setObjectName(u"ScanDirectoryPageSubContainer")
        self.horizontalLayout_118 = QHBoxLayout(self.ScanDirectoryPageSubContainer)
        self.horizontalLayout_118.setSpacing(0)
        self.horizontalLayout_118.setObjectName(u"horizontalLayout_118")
        self.horizontalLayout_118.setContentsMargins(0, 0, 0, 0)
        self.centerContent3 = QWidget(self.ScanDirectoryPageSubContainer)
        self.centerContent3.setObjectName(u"centerContent3")
        self.centerContent3.setMinimumSize(QSize(950, 1000))
        self.centerContent3.setMaximumSize(QSize(950, 16777215))
        self.horizontalLayout_119 = QHBoxLayout(self.centerContent3)
        self.horizontalLayout_119.setSpacing(0)
        self.horizontalLayout_119.setObjectName(u"horizontalLayout_119")
        self.horizontalLayout_119.setContentsMargins(0, 50, 0, 0)
        self.widget_68 = QWidget(self.centerContent3)
        self.widget_68.setObjectName(u"widget_68")
        self.widget_68.setMinimumSize(QSize(0, 700))
        self.widget_68.setMaximumSize(QSize(16777215, 700))
        self.horizontalLayout_120 = QHBoxLayout(self.widget_68)
        self.horizontalLayout_120.setSpacing(0)
        self.horizontalLayout_120.setObjectName(u"horizontalLayout_120")
        self.horizontalLayout_120.setContentsMargins(0, 0, 0, 0)
        self.widget_69 = QWidget(self.widget_68)
        self.widget_69.setObjectName(u"widget_69")
        self.horizontalLayout_138 = QHBoxLayout(self.widget_69)
        self.horizontalLayout_138.setObjectName(u"horizontalLayout_138")
        self.left2 = QWidget(self.widget_69)
        self.left2.setObjectName(u"left2")
        self.left2.setMinimumSize(QSize(453, 0))
        self.left2.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_29 = QVBoxLayout(self.left2)
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_3 = QStackedWidget(self.left2)
        self.stackedWidget_3.setObjectName(u"stackedWidget_3")
        self.scanningProcessPage2 = QWidget()
        self.scanningProcessPage2.setObjectName(u"scanningProcessPage2")
        self.horizontalLayout_270 = QHBoxLayout(self.scanningProcessPage2)
        self.horizontalLayout_270.setObjectName(u"horizontalLayout_270")
        self.widget_83 = QWidget(self.scanningProcessPage2)
        self.widget_83.setObjectName(u"widget_83")
        self.widget_83.setMinimumSize(QSize(0, 650))
        self.verticalLayout_30 = QVBoxLayout(self.widget_83)
        self.verticalLayout_30.setSpacing(0)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.widget_84 = QWidget(self.widget_83)
        self.widget_84.setObjectName(u"widget_84")
        self.horizontalLayout_139 = QHBoxLayout(self.widget_84)
        self.horizontalLayout_139.setSpacing(0)
        self.horizontalLayout_139.setObjectName(u"horizontalLayout_139")
        self.horizontalLayout_139.setContentsMargins(0, 0, 0, 0)
        self.frame_43 = QFrame(self.widget_84)
        self.frame_43.setObjectName(u"frame_43")
        self.frame_43.setFrameShape(QFrame.StyledPanel)
        self.frame_43.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_121 = QHBoxLayout(self.frame_43)
        self.horizontalLayout_121.setObjectName(u"horizontalLayout_121")
        self.circle2 = QFrame(self.frame_43)
        self.circle2.setObjectName(u"circle2")
        self.circle2.setMinimumSize(QSize(150, 150))
        self.circle2.setMaximumSize(QSize(150, 150))
        self.circle2.setFrameShape(QFrame.StyledPanel)
        self.circle2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_140 = QHBoxLayout(self.circle2)
        self.horizontalLayout_140.setObjectName(u"horizontalLayout_140")
        self.percent2 = QLabel(self.circle2)
        self.percent2.setObjectName(u"percent2")
        self.percent2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_140.addWidget(self.percent2)


        self.horizontalLayout_121.addWidget(self.circle2)


        self.horizontalLayout_139.addWidget(self.frame_43)


        self.verticalLayout_30.addWidget(self.widget_84)

        self.data2 = QWidget(self.widget_83)
        self.data2.setObjectName(u"data2")
        self.verticalLayout_21 = QVBoxLayout(self.data2)
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(30, 0, 30, 0)
        self.widget_70 = QWidget(self.data2)
        self.widget_70.setObjectName(u"widget_70")
        self.horizontalLayout_141 = QHBoxLayout(self.widget_70)
        self.horizontalLayout_141.setSpacing(0)
        self.horizontalLayout_141.setObjectName(u"horizontalLayout_141")
        self.horizontalLayout_141.setContentsMargins(0, 0, 0, 0)
        self.widget_71 = QWidget(self.widget_70)
        self.widget_71.setObjectName(u"widget_71")
        self.verticalLayout_31 = QVBoxLayout(self.widget_71)
        self.verticalLayout_31.setSpacing(0)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.verticalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.widget_72 = QWidget(self.widget_71)
        self.widget_72.setObjectName(u"widget_72")
        self.horizontalLayout_142 = QHBoxLayout(self.widget_72)
        self.horizontalLayout_142.setObjectName(u"horizontalLayout_142")
        self.label_28 = QLabel(self.widget_72)
        self.label_28.setObjectName(u"label_28")

        self.horizontalLayout_142.addWidget(self.label_28)


        self.verticalLayout_31.addWidget(self.widget_72)

        self.widget_85 = QWidget(self.widget_71)
        self.widget_85.setObjectName(u"widget_85")
        self.horizontalLayout_143 = QHBoxLayout(self.widget_85)
        self.horizontalLayout_143.setObjectName(u"horizontalLayout_143")
        self.label_29 = QLabel(self.widget_85)
        self.label_29.setObjectName(u"label_29")

        self.horizontalLayout_143.addWidget(self.label_29)


        self.verticalLayout_31.addWidget(self.widget_85)

        self.widget_86 = QWidget(self.widget_71)
        self.widget_86.setObjectName(u"widget_86")
        self.horizontalLayout_144 = QHBoxLayout(self.widget_86)
        self.horizontalLayout_144.setObjectName(u"horizontalLayout_144")
        self.label_30 = QLabel(self.widget_86)
        self.label_30.setObjectName(u"label_30")

        self.horizontalLayout_144.addWidget(self.label_30)


        self.verticalLayout_31.addWidget(self.widget_86)


        self.horizontalLayout_141.addWidget(self.widget_71)

        self.widget_87 = QWidget(self.widget_70)
        self.widget_87.setObjectName(u"widget_87")
        self.verticalLayout_32 = QVBoxLayout(self.widget_87)
        self.verticalLayout_32.setSpacing(0)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_32.setContentsMargins(0, 0, 0, 0)
        self.widget_88 = QWidget(self.widget_87)
        self.widget_88.setObjectName(u"widget_88")
        self.horizontalLayout_145 = QHBoxLayout(self.widget_88)
        self.horizontalLayout_145.setObjectName(u"horizontalLayout_145")
        self.label_31 = QLabel(self.widget_88)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_145.addWidget(self.label_31)


        self.verticalLayout_32.addWidget(self.widget_88)

        self.widget_89 = QWidget(self.widget_87)
        self.widget_89.setObjectName(u"widget_89")
        self.horizontalLayout_146 = QHBoxLayout(self.widget_89)
        self.horizontalLayout_146.setObjectName(u"horizontalLayout_146")
        self.label_32 = QLabel(self.widget_89)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_146.addWidget(self.label_32)


        self.verticalLayout_32.addWidget(self.widget_89)

        self.widget_90 = QWidget(self.widget_87)
        self.widget_90.setObjectName(u"widget_90")
        self.horizontalLayout_147 = QHBoxLayout(self.widget_90)
        self.horizontalLayout_147.setObjectName(u"horizontalLayout_147")
        self.label_33 = QLabel(self.widget_90)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_147.addWidget(self.label_33)


        self.verticalLayout_32.addWidget(self.widget_90)


        self.horizontalLayout_141.addWidget(self.widget_87)


        self.verticalLayout_21.addWidget(self.widget_70)


        self.verticalLayout_30.addWidget(self.data2)

        self.widget_91 = QWidget(self.widget_83)
        self.widget_91.setObjectName(u"widget_91")
        self.verticalLayout_33 = QVBoxLayout(self.widget_91)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.frame_44 = QFrame(self.widget_91)
        self.frame_44.setObjectName(u"frame_44")
        self.frame_44.setFrameShape(QFrame.StyledPanel)
        self.frame_44.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_148 = QHBoxLayout(self.frame_44)
        self.horizontalLayout_148.setObjectName(u"horizontalLayout_148")
        self.pauseScan2 = QPushButton(self.frame_44)
        self.pauseScan2.setObjectName(u"pauseScan2")
        self.pauseScan2.setIcon(icon13)
        self.pauseScan2.setIconSize(QSize(24, 24))

        self.horizontalLayout_148.addWidget(self.pauseScan2)


        self.verticalLayout_33.addWidget(self.frame_44)

        self.frame_45 = QFrame(self.widget_91)
        self.frame_45.setObjectName(u"frame_45")
        self.frame_45.setFrameShape(QFrame.StyledPanel)
        self.frame_45.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_149 = QHBoxLayout(self.frame_45)
        self.horizontalLayout_149.setObjectName(u"horizontalLayout_149")
        self.endScan2 = QPushButton(self.frame_45)
        self.endScan2.setObjectName(u"endScan2")
        self.endScan2.setIcon(icon14)
        self.endScan2.setIconSize(QSize(24, 24))

        self.horizontalLayout_149.addWidget(self.endScan2)


        self.verticalLayout_33.addWidget(self.frame_45)


        self.verticalLayout_30.addWidget(self.widget_91)


        self.horizontalLayout_270.addWidget(self.widget_83)

        self.stackedWidget_3.addWidget(self.scanningProcessPage2)
        self.everythingLooksGood2 = QWidget()
        self.everythingLooksGood2.setObjectName(u"everythingLooksGood2")
        self.horizontalLayout_279 = QHBoxLayout(self.everythingLooksGood2)
        self.horizontalLayout_279.setObjectName(u"horizontalLayout_279")
        self.widget_184 = QWidget(self.everythingLooksGood2)
        self.widget_184.setObjectName(u"widget_184")
        self.verticalLayout_78 = QVBoxLayout(self.widget_184)
        self.verticalLayout_78.setSpacing(0)
        self.verticalLayout_78.setObjectName(u"verticalLayout_78")
        self.verticalLayout_78.setContentsMargins(0, 50, 0, 250)
        self.widget_185 = QWidget(self.widget_184)
        self.widget_185.setObjectName(u"widget_185")
        self.widget_185.setMinimumSize(QSize(0, 200))
        self.widget_185.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_79 = QVBoxLayout(self.widget_185)
        self.verticalLayout_79.setSpacing(0)
        self.verticalLayout_79.setObjectName(u"verticalLayout_79")
        self.verticalLayout_79.setContentsMargins(0, 0, 0, 0)
        self.widget_186 = QWidget(self.widget_185)
        self.widget_186.setObjectName(u"widget_186")
        self.horizontalLayout_271 = QHBoxLayout(self.widget_186)
        self.horizontalLayout_271.setSpacing(0)
        self.horizontalLayout_271.setObjectName(u"horizontalLayout_271")
        self.horizontalLayout_271.setContentsMargins(0, 0, 0, 0)
        self.frame_81 = QFrame(self.widget_186)
        self.frame_81.setObjectName(u"frame_81")
        self.frame_81.setFrameShape(QFrame.StyledPanel)
        self.frame_81.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_272 = QHBoxLayout(self.frame_81)
        self.horizontalLayout_272.setObjectName(u"horizontalLayout_272")
        self.label_63 = QLabel(self.frame_81)
        self.label_63.setObjectName(u"label_63")
        self.label_63.setMinimumSize(QSize(100, 100))
        self.label_63.setMaximumSize(QSize(100, 100))
        self.label_63.setPixmap(QPixmap(u":/images/resources/images/everythingLooksGood1.png"))
        self.label_63.setScaledContents(True)

        self.horizontalLayout_272.addWidget(self.label_63)


        self.horizontalLayout_271.addWidget(self.frame_81)


        self.verticalLayout_79.addWidget(self.widget_186)

        self.widget_187 = QWidget(self.widget_185)
        self.widget_187.setObjectName(u"widget_187")
        self.verticalLayout_80 = QVBoxLayout(self.widget_187)
        self.verticalLayout_80.setSpacing(0)
        self.verticalLayout_80.setObjectName(u"verticalLayout_80")
        self.verticalLayout_80.setContentsMargins(0, 0, 0, 0)
        self.widget_188 = QWidget(self.widget_187)
        self.widget_188.setObjectName(u"widget_188")
        self.horizontalLayout_273 = QHBoxLayout(self.widget_188)
        self.horizontalLayout_273.setSpacing(0)
        self.horizontalLayout_273.setObjectName(u"horizontalLayout_273")
        self.horizontalLayout_273.setContentsMargins(0, 0, 0, 0)
        self.frame_82 = QFrame(self.widget_188)
        self.frame_82.setObjectName(u"frame_82")
        self.frame_82.setFrameShape(QFrame.StyledPanel)
        self.frame_82.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_274 = QHBoxLayout(self.frame_82)
        self.horizontalLayout_274.setSpacing(0)
        self.horizontalLayout_274.setObjectName(u"horizontalLayout_274")
        self.horizontalLayout_274.setContentsMargins(0, 0, 0, 0)
        self.EveryThingLooksGoodLabel2 = QLabel(self.frame_82)
        self.EveryThingLooksGoodLabel2.setObjectName(u"EveryThingLooksGoodLabel2")
        self.EveryThingLooksGoodLabel2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_274.addWidget(self.EveryThingLooksGoodLabel2)


        self.horizontalLayout_273.addWidget(self.frame_82)


        self.verticalLayout_80.addWidget(self.widget_188)

        self.widget_189 = QWidget(self.widget_187)
        self.widget_189.setObjectName(u"widget_189")
        self.horizontalLayout_275 = QHBoxLayout(self.widget_189)
        self.horizontalLayout_275.setSpacing(0)
        self.horizontalLayout_275.setObjectName(u"horizontalLayout_275")
        self.horizontalLayout_275.setContentsMargins(0, 0, 0, 0)
        self.frame_83 = QFrame(self.widget_189)
        self.frame_83.setObjectName(u"frame_83")
        self.frame_83.setFrameShape(QFrame.StyledPanel)
        self.frame_83.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_276 = QHBoxLayout(self.frame_83)
        self.horizontalLayout_276.setSpacing(0)
        self.horizontalLayout_276.setObjectName(u"horizontalLayout_276")
        self.horizontalLayout_276.setContentsMargins(0, 0, 0, 0)
        self.label_65 = QLabel(self.frame_83)
        self.label_65.setObjectName(u"label_65")
        self.label_65.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_276.addWidget(self.label_65)


        self.horizontalLayout_275.addWidget(self.frame_83)


        self.verticalLayout_80.addWidget(self.widget_189)


        self.verticalLayout_79.addWidget(self.widget_187)


        self.verticalLayout_78.addWidget(self.widget_185, 0, Qt.AlignTop)

        self.widget_190 = QWidget(self.widget_184)
        self.widget_190.setObjectName(u"widget_190")
        sizePolicy.setHeightForWidth(self.widget_190.sizePolicy().hasHeightForWidth())
        self.widget_190.setSizePolicy(sizePolicy)
        self.verticalLayout_81 = QVBoxLayout(self.widget_190)
        self.verticalLayout_81.setSpacing(0)
        self.verticalLayout_81.setObjectName(u"verticalLayout_81")
        self.verticalLayout_81.setContentsMargins(0, 0, 0, 0)
        self.frame_84 = QFrame(self.widget_190)
        self.frame_84.setObjectName(u"frame_84")
        self.frame_84.setFrameShape(QFrame.StyledPanel)
        self.frame_84.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_277 = QHBoxLayout(self.frame_84)
        self.horizontalLayout_277.setObjectName(u"horizontalLayout_277")
        self.pushButton_6 = QPushButton(self.frame_84)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setIcon(icon15)
        self.pushButton_6.setIconSize(QSize(24, 24))

        self.horizontalLayout_277.addWidget(self.pushButton_6)


        self.verticalLayout_81.addWidget(self.frame_84)

        self.frame_85 = QFrame(self.widget_190)
        self.frame_85.setObjectName(u"frame_85")
        self.frame_85.setFrameShape(QFrame.StyledPanel)
        self.frame_85.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_278 = QHBoxLayout(self.frame_85)
        self.horizontalLayout_278.setObjectName(u"horizontalLayout_278")
        self.pushButton_7 = QPushButton(self.frame_85)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setIcon(icon15)
        self.pushButton_7.setIconSize(QSize(24, 24))

        self.horizontalLayout_278.addWidget(self.pushButton_7)


        self.verticalLayout_81.addWidget(self.frame_85)


        self.verticalLayout_78.addWidget(self.widget_190)


        self.horizontalLayout_279.addWidget(self.widget_184)

        self.stackedWidget_3.addWidget(self.everythingLooksGood2)
        self.Dangerpage2 = QWidget()
        self.Dangerpage2.setObjectName(u"Dangerpage2")
        self.horizontalLayout_290 = QHBoxLayout(self.Dangerpage2)
        self.horizontalLayout_290.setObjectName(u"horizontalLayout_290")
        self.widget_191 = QWidget(self.Dangerpage2)
        self.widget_191.setObjectName(u"widget_191")
        self.verticalLayout_82 = QVBoxLayout(self.widget_191)
        self.verticalLayout_82.setSpacing(0)
        self.verticalLayout_82.setObjectName(u"verticalLayout_82")
        self.verticalLayout_82.setContentsMargins(0, 50, 0, 250)
        self.widget_192 = QWidget(self.widget_191)
        self.widget_192.setObjectName(u"widget_192")
        self.widget_192.setMinimumSize(QSize(0, 200))
        self.widget_192.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_83 = QVBoxLayout(self.widget_192)
        self.verticalLayout_83.setSpacing(0)
        self.verticalLayout_83.setObjectName(u"verticalLayout_83")
        self.verticalLayout_83.setContentsMargins(0, 0, 0, 0)
        self.widget_193 = QWidget(self.widget_192)
        self.widget_193.setObjectName(u"widget_193")
        self.horizontalLayout_280 = QHBoxLayout(self.widget_193)
        self.horizontalLayout_280.setSpacing(0)
        self.horizontalLayout_280.setObjectName(u"horizontalLayout_280")
        self.horizontalLayout_280.setContentsMargins(0, 0, 0, 0)
        self.frame_86 = QFrame(self.widget_193)
        self.frame_86.setObjectName(u"frame_86")
        self.frame_86.setFrameShape(QFrame.StyledPanel)
        self.frame_86.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_281 = QHBoxLayout(self.frame_86)
        self.horizontalLayout_281.setObjectName(u"horizontalLayout_281")
        self.label_66 = QLabel(self.frame_86)
        self.label_66.setObjectName(u"label_66")
        self.label_66.setMinimumSize(QSize(100, 100))
        self.label_66.setMaximumSize(QSize(100, 100))
        self.label_66.setPixmap(QPixmap(u":/images/resources/images/threatFound.png"))
        self.label_66.setScaledContents(True)

        self.horizontalLayout_281.addWidget(self.label_66)


        self.horizontalLayout_280.addWidget(self.frame_86)


        self.verticalLayout_83.addWidget(self.widget_193)

        self.widget_194 = QWidget(self.widget_192)
        self.widget_194.setObjectName(u"widget_194")
        self.verticalLayout_84 = QVBoxLayout(self.widget_194)
        self.verticalLayout_84.setSpacing(0)
        self.verticalLayout_84.setObjectName(u"verticalLayout_84")
        self.verticalLayout_84.setContentsMargins(0, 0, 0, 0)
        self.widget_195 = QWidget(self.widget_194)
        self.widget_195.setObjectName(u"widget_195")
        self.horizontalLayout_282 = QHBoxLayout(self.widget_195)
        self.horizontalLayout_282.setSpacing(0)
        self.horizontalLayout_282.setObjectName(u"horizontalLayout_282")
        self.horizontalLayout_282.setContentsMargins(0, 0, 0, 0)
        self.frame_87 = QFrame(self.widget_195)
        self.frame_87.setObjectName(u"frame_87")
        self.frame_87.setFrameShape(QFrame.StyledPanel)
        self.frame_87.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_283 = QHBoxLayout(self.frame_87)
        self.horizontalLayout_283.setSpacing(0)
        self.horizontalLayout_283.setObjectName(u"horizontalLayout_283")
        self.horizontalLayout_283.setContentsMargins(0, 0, 0, 0)
        self.DangerLabel2 = QLabel(self.frame_87)
        self.DangerLabel2.setObjectName(u"DangerLabel2")
        self.DangerLabel2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_283.addWidget(self.DangerLabel2)


        self.horizontalLayout_282.addWidget(self.frame_87)


        self.verticalLayout_84.addWidget(self.widget_195)

        self.widget_196 = QWidget(self.widget_194)
        self.widget_196.setObjectName(u"widget_196")
        self.horizontalLayout_284 = QHBoxLayout(self.widget_196)
        self.horizontalLayout_284.setSpacing(0)
        self.horizontalLayout_284.setObjectName(u"horizontalLayout_284")
        self.horizontalLayout_284.setContentsMargins(0, 0, 0, 0)
        self.frame_88 = QFrame(self.widget_196)
        self.frame_88.setObjectName(u"frame_88")
        self.frame_88.setFrameShape(QFrame.StyledPanel)
        self.frame_88.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_285 = QHBoxLayout(self.frame_88)
        self.horizontalLayout_285.setSpacing(0)
        self.horizontalLayout_285.setObjectName(u"horizontalLayout_285")
        self.horizontalLayout_285.setContentsMargins(0, 0, 0, 0)
        self.label_67 = QLabel(self.frame_88)
        self.label_67.setObjectName(u"label_67")
        self.label_67.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_285.addWidget(self.label_67)


        self.horizontalLayout_284.addWidget(self.frame_88)


        self.verticalLayout_84.addWidget(self.widget_196)


        self.verticalLayout_83.addWidget(self.widget_194)


        self.verticalLayout_82.addWidget(self.widget_192, 0, Qt.AlignTop)

        self.widget_197 = QWidget(self.widget_191)
        self.widget_197.setObjectName(u"widget_197")
        sizePolicy.setHeightForWidth(self.widget_197.sizePolicy().hasHeightForWidth())
        self.widget_197.setSizePolicy(sizePolicy)
        self.verticalLayout_85 = QVBoxLayout(self.widget_197)
        self.verticalLayout_85.setSpacing(0)
        self.verticalLayout_85.setObjectName(u"verticalLayout_85")
        self.verticalLayout_85.setContentsMargins(0, 0, 0, 0)
        self.widget_198 = QWidget(self.widget_197)
        self.widget_198.setObjectName(u"widget_198")
        self.horizontalLayout_286 = QHBoxLayout(self.widget_198)
        self.horizontalLayout_286.setSpacing(0)
        self.horizontalLayout_286.setObjectName(u"horizontalLayout_286")
        self.horizontalLayout_286.setContentsMargins(0, 0, 0, 0)
        self.frame_89 = QFrame(self.widget_198)
        self.frame_89.setObjectName(u"frame_89")
        self.frame_89.setFrameShape(QFrame.StyledPanel)
        self.frame_89.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_287 = QHBoxLayout(self.frame_89)
        self.horizontalLayout_287.setObjectName(u"horizontalLayout_287")
        self.pushButton_8 = QPushButton(self.frame_89)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setIcon(icon8)
        self.pushButton_8.setIconSize(QSize(24, 24))

        self.horizontalLayout_287.addWidget(self.pushButton_8)


        self.horizontalLayout_286.addWidget(self.frame_89)


        self.verticalLayout_85.addWidget(self.widget_198)

        self.widget_199 = QWidget(self.widget_197)
        self.widget_199.setObjectName(u"widget_199")
        self.horizontalLayout_288 = QHBoxLayout(self.widget_199)
        self.horizontalLayout_288.setSpacing(0)
        self.horizontalLayout_288.setObjectName(u"horizontalLayout_288")
        self.horizontalLayout_288.setContentsMargins(0, 0, 0, 0)
        self.frame_90 = QFrame(self.widget_199)
        self.frame_90.setObjectName(u"frame_90")
        self.frame_90.setFrameShape(QFrame.StyledPanel)
        self.frame_90.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_289 = QHBoxLayout(self.frame_90)
        self.horizontalLayout_289.setObjectName(u"horizontalLayout_289")
        self.pushButton_9 = QPushButton(self.frame_90)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setIcon(icon15)
        self.pushButton_9.setIconSize(QSize(24, 24))

        self.horizontalLayout_289.addWidget(self.pushButton_9)


        self.horizontalLayout_288.addWidget(self.frame_90)


        self.verticalLayout_85.addWidget(self.widget_199)


        self.verticalLayout_82.addWidget(self.widget_197)


        self.horizontalLayout_290.addWidget(self.widget_191)

        self.stackedWidget_3.addWidget(self.Dangerpage2)

        self.verticalLayout_29.addWidget(self.stackedWidget_3)


        self.horizontalLayout_138.addWidget(self.left2)


        self.horizontalLayout_120.addWidget(self.widget_69)

        self.widget_92 = QWidget(self.widget_68)
        self.widget_92.setObjectName(u"widget_92")
        self.horizontalLayout_150 = QHBoxLayout(self.widget_92)
        self.horizontalLayout_150.setObjectName(u"horizontalLayout_150")
        self.right2 = QWidget(self.widget_92)
        self.right2.setObjectName(u"right2")
        self.right2.setMinimumSize(QSize(453, 0))
        self.right2.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_34 = QVBoxLayout(self.right2)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.widget_93 = QWidget(self.right2)
        self.widget_93.setObjectName(u"widget_93")
        self.widget_93.setMinimumSize(QSize(0, 135))
        self.widget_93.setMaximumSize(QSize(16777215, 135))
        self.verticalLayout_35 = QVBoxLayout(self.widget_93)
        self.verticalLayout_35.setSpacing(11)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.verticalLayout_35.setContentsMargins(11, 11, 11, 11)
        self.widget_94 = QWidget(self.widget_93)
        self.widget_94.setObjectName(u"widget_94")
        self.horizontalLayout_151 = QHBoxLayout(self.widget_94)
        self.horizontalLayout_151.setSpacing(0)
        self.horizontalLayout_151.setObjectName(u"horizontalLayout_151")
        self.horizontalLayout_151.setContentsMargins(0, 0, 0, 0)
        self.frame_46 = QFrame(self.widget_94)
        self.frame_46.setObjectName(u"frame_46")
        self.frame_46.setFrameShape(QFrame.StyledPanel)
        self.frame_46.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_152 = QHBoxLayout(self.frame_46)
        self.horizontalLayout_152.setSpacing(0)
        self.horizontalLayout_152.setObjectName(u"horizontalLayout_152")
        self.horizontalLayout_152.setContentsMargins(0, 0, 0, 0)
        self.pageHeading2 = QLabel(self.frame_46)
        self.pageHeading2.setObjectName(u"pageHeading2")

        self.horizontalLayout_152.addWidget(self.pageHeading2)


        self.horizontalLayout_151.addWidget(self.frame_46)


        self.verticalLayout_35.addWidget(self.widget_94)

        self.widget_95 = QWidget(self.widget_93)
        self.widget_95.setObjectName(u"widget_95")
        self.horizontalLayout_153 = QHBoxLayout(self.widget_95)
        self.horizontalLayout_153.setSpacing(0)
        self.horizontalLayout_153.setObjectName(u"horizontalLayout_153")
        self.horizontalLayout_153.setContentsMargins(0, 0, 0, 0)
        self.frame_47 = QFrame(self.widget_95)
        self.frame_47.setObjectName(u"frame_47")
        self.frame_47.setFrameShape(QFrame.StyledPanel)
        self.frame_47.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_154 = QHBoxLayout(self.frame_47)
        self.horizontalLayout_154.setSpacing(0)
        self.horizontalLayout_154.setObjectName(u"horizontalLayout_154")
        self.horizontalLayout_154.setContentsMargins(0, 0, 0, 0)
        self.label_34 = QLabel(self.frame_47)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setStyleSheet(u"")
        self.label_34.setWordWrap(True)

        self.horizontalLayout_154.addWidget(self.label_34)


        self.horizontalLayout_153.addWidget(self.frame_47)


        self.verticalLayout_35.addWidget(self.widget_95)


        self.verticalLayout_34.addWidget(self.widget_93)

        self.widget_96 = QWidget(self.right2)
        self.widget_96.setObjectName(u"widget_96")
        self.widget_96.setMinimumSize(QSize(0, 70))
        self.widget_96.setMaximumSize(QSize(16777215, 70))
        self.verticalLayout_36 = QVBoxLayout(self.widget_96)
        self.verticalLayout_36.setSpacing(0)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.verticalLayout_36.setContentsMargins(11, 0, 11, 0)
        self.frame_48 = QFrame(self.widget_96)
        self.frame_48.setObjectName(u"frame_48")
        self.frame_48.setFrameShape(QFrame.StyledPanel)
        self.frame_48.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_155 = QHBoxLayout(self.frame_48)
        self.horizontalLayout_155.setObjectName(u"horizontalLayout_155")
        self.scanPage2 = QPushButton(self.frame_48)
        self.scanPage2.setObjectName(u"scanPage2")
        self.scanPage2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_155.addWidget(self.scanPage2)


        self.verticalLayout_36.addWidget(self.frame_48)


        self.verticalLayout_34.addWidget(self.widget_96)

        self.widget_97 = QWidget(self.right2)
        self.widget_97.setObjectName(u"widget_97")
        self.verticalLayout_69 = QVBoxLayout(self.widget_97)
        self.verticalLayout_69.setObjectName(u"verticalLayout_69")
        self.widget_166 = QWidget(self.widget_97)
        self.widget_166.setObjectName(u"widget_166")
        self.horizontalLayout_246 = QHBoxLayout(self.widget_166)
        self.horizontalLayout_246.setObjectName(u"horizontalLayout_246")
        self.horizontalLayout_246.setContentsMargins(0, 0, 0, 0)
        self.label_59 = QLabel(self.widget_166)
        self.label_59.setObjectName(u"label_59")
        self.label_59.setWordWrap(True)

        self.horizontalLayout_246.addWidget(self.label_59)


        self.verticalLayout_69.addWidget(self.widget_166, 0, Qt.AlignTop)

        self.widget_167 = QWidget(self.widget_97)
        self.widget_167.setObjectName(u"widget_167")
        sizePolicy.setHeightForWidth(self.widget_167.sizePolicy().hasHeightForWidth())
        self.widget_167.setSizePolicy(sizePolicy)
        self.horizontalLayout_247 = QHBoxLayout(self.widget_167)
        self.horizontalLayout_247.setSpacing(0)
        self.horizontalLayout_247.setObjectName(u"horizontalLayout_247")
        self.horizontalLayout_247.setContentsMargins(0, 0, 0, 0)
        self.listWidget1 = QListWidget(self.widget_167)
        self.listWidget1.setObjectName(u"listWidget1")

        self.horizontalLayout_247.addWidget(self.listWidget1)


        self.verticalLayout_69.addWidget(self.widget_167)


        self.verticalLayout_34.addWidget(self.widget_97)


        self.horizontalLayout_150.addWidget(self.right2)


        self.horizontalLayout_120.addWidget(self.widget_92)


        self.horizontalLayout_119.addWidget(self.widget_68, 0, Qt.AlignTop)


        self.horizontalLayout_118.addWidget(self.centerContent3)


        self.horizontalLayout_156.addWidget(self.ScanDirectoryPageSubContainer)

        self.scrollArea_3.setWidget(self.scrollAreaWidgetContents_3)

        self.horizontalLayout_114.addWidget(self.scrollArea_3)

        self.stackedWidget.addWidget(self.ScanDirectoryPage)
        self.ScanFilePage = QWidget()
        self.ScanFilePage.setObjectName(u"ScanFilePage")
        self.horizontalLayout_157 = QHBoxLayout(self.ScanFilePage)
        self.horizontalLayout_157.setSpacing(0)
        self.horizontalLayout_157.setObjectName(u"horizontalLayout_157")
        self.horizontalLayout_157.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_4 = QScrollArea(self.ScanFilePage)
        self.scrollArea_4.setObjectName(u"scrollArea_4")
        self.scrollArea_4.setWidgetResizable(True)
        self.scrollAreaWidgetContents_4 = QWidget()
        self.scrollAreaWidgetContents_4.setObjectName(u"scrollAreaWidgetContents_4")
        self.scrollAreaWidgetContents_4.setGeometry(QRect(0, 0, 950, 1000))
        self.horizontalLayout_180 = QHBoxLayout(self.scrollAreaWidgetContents_4)
        self.horizontalLayout_180.setSpacing(0)
        self.horizontalLayout_180.setObjectName(u"horizontalLayout_180")
        self.horizontalLayout_180.setContentsMargins(0, 0, 0, 0)
        self.ScanFilePageSubContainer = QWidget(self.scrollAreaWidgetContents_4)
        self.ScanFilePageSubContainer.setObjectName(u"ScanFilePageSubContainer")
        self.horizontalLayout_158 = QHBoxLayout(self.ScanFilePageSubContainer)
        self.horizontalLayout_158.setSpacing(0)
        self.horizontalLayout_158.setObjectName(u"horizontalLayout_158")
        self.horizontalLayout_158.setContentsMargins(0, 0, 0, 0)
        self.centerContent4 = QWidget(self.ScanFilePageSubContainer)
        self.centerContent4.setObjectName(u"centerContent4")
        self.centerContent4.setMinimumSize(QSize(950, 1000))
        self.centerContent4.setMaximumSize(QSize(950, 16777215))
        self.horizontalLayout_159 = QHBoxLayout(self.centerContent4)
        self.horizontalLayout_159.setSpacing(0)
        self.horizontalLayout_159.setObjectName(u"horizontalLayout_159")
        self.horizontalLayout_159.setContentsMargins(0, 50, 0, 0)
        self.widget_98 = QWidget(self.centerContent4)
        self.widget_98.setObjectName(u"widget_98")
        self.widget_98.setMinimumSize(QSize(0, 700))
        self.widget_98.setMaximumSize(QSize(16777215, 700))
        self.horizontalLayout_160 = QHBoxLayout(self.widget_98)
        self.horizontalLayout_160.setSpacing(0)
        self.horizontalLayout_160.setObjectName(u"horizontalLayout_160")
        self.horizontalLayout_160.setContentsMargins(0, 0, 0, 0)
        self.widget_99 = QWidget(self.widget_98)
        self.widget_99.setObjectName(u"widget_99")
        self.horizontalLayout_161 = QHBoxLayout(self.widget_99)
        self.horizontalLayout_161.setObjectName(u"horizontalLayout_161")
        self.left3 = QWidget(self.widget_99)
        self.left3.setObjectName(u"left3")
        self.left3.setMinimumSize(QSize(453, 0))
        self.left3.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_37 = QVBoxLayout(self.left3)
        self.verticalLayout_37.setSpacing(0)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.verticalLayout_37.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_4 = QStackedWidget(self.left3)
        self.stackedWidget_4.setObjectName(u"stackedWidget_4")
        self.scanningProcessPage3 = QWidget()
        self.scanningProcessPage3.setObjectName(u"scanningProcessPage3")
        self.horizontalLayout_291 = QHBoxLayout(self.scanningProcessPage3)
        self.horizontalLayout_291.setObjectName(u"horizontalLayout_291")
        self.widget_100 = QWidget(self.scanningProcessPage3)
        self.widget_100.setObjectName(u"widget_100")
        self.widget_100.setMinimumSize(QSize(0, 650))
        self.verticalLayout_38 = QVBoxLayout(self.widget_100)
        self.verticalLayout_38.setSpacing(0)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.verticalLayout_38.setContentsMargins(0, 0, 0, 0)
        self.widget_101 = QWidget(self.widget_100)
        self.widget_101.setObjectName(u"widget_101")
        self.horizontalLayout_162 = QHBoxLayout(self.widget_101)
        self.horizontalLayout_162.setSpacing(0)
        self.horizontalLayout_162.setObjectName(u"horizontalLayout_162")
        self.horizontalLayout_162.setContentsMargins(0, 0, 0, 0)
        self.frame_49 = QFrame(self.widget_101)
        self.frame_49.setObjectName(u"frame_49")
        self.frame_49.setFrameShape(QFrame.StyledPanel)
        self.frame_49.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_163 = QHBoxLayout(self.frame_49)
        self.horizontalLayout_163.setObjectName(u"horizontalLayout_163")
        self.circle3 = QFrame(self.frame_49)
        self.circle3.setObjectName(u"circle3")
        self.circle3.setMinimumSize(QSize(150, 150))
        self.circle3.setMaximumSize(QSize(150, 150))
        self.circle3.setFrameShape(QFrame.StyledPanel)
        self.circle3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_164 = QHBoxLayout(self.circle3)
        self.horizontalLayout_164.setObjectName(u"horizontalLayout_164")
        self.percent3 = QLabel(self.circle3)
        self.percent3.setObjectName(u"percent3")
        self.percent3.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_164.addWidget(self.percent3)


        self.horizontalLayout_163.addWidget(self.circle3)


        self.horizontalLayout_162.addWidget(self.frame_49)


        self.verticalLayout_38.addWidget(self.widget_101)

        self.data3 = QWidget(self.widget_100)
        self.data3.setObjectName(u"data3")
        self.verticalLayout_39 = QVBoxLayout(self.data3)
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(30, 0, 30, 0)
        self.widget_102 = QWidget(self.data3)
        self.widget_102.setObjectName(u"widget_102")
        self.horizontalLayout_165 = QHBoxLayout(self.widget_102)
        self.horizontalLayout_165.setSpacing(0)
        self.horizontalLayout_165.setObjectName(u"horizontalLayout_165")
        self.horizontalLayout_165.setContentsMargins(0, 0, 0, 0)
        self.widget_103 = QWidget(self.widget_102)
        self.widget_103.setObjectName(u"widget_103")
        self.verticalLayout_40 = QVBoxLayout(self.widget_103)
        self.verticalLayout_40.setSpacing(0)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.verticalLayout_40.setContentsMargins(0, 0, 0, 0)
        self.widget_104 = QWidget(self.widget_103)
        self.widget_104.setObjectName(u"widget_104")
        self.horizontalLayout_166 = QHBoxLayout(self.widget_104)
        self.horizontalLayout_166.setObjectName(u"horizontalLayout_166")
        self.label_35 = QLabel(self.widget_104)
        self.label_35.setObjectName(u"label_35")

        self.horizontalLayout_166.addWidget(self.label_35)


        self.verticalLayout_40.addWidget(self.widget_104)

        self.widget_105 = QWidget(self.widget_103)
        self.widget_105.setObjectName(u"widget_105")
        self.horizontalLayout_167 = QHBoxLayout(self.widget_105)
        self.horizontalLayout_167.setObjectName(u"horizontalLayout_167")
        self.label_36 = QLabel(self.widget_105)
        self.label_36.setObjectName(u"label_36")

        self.horizontalLayout_167.addWidget(self.label_36)


        self.verticalLayout_40.addWidget(self.widget_105)

        self.widget_106 = QWidget(self.widget_103)
        self.widget_106.setObjectName(u"widget_106")
        self.horizontalLayout_168 = QHBoxLayout(self.widget_106)
        self.horizontalLayout_168.setObjectName(u"horizontalLayout_168")
        self.label_37 = QLabel(self.widget_106)
        self.label_37.setObjectName(u"label_37")

        self.horizontalLayout_168.addWidget(self.label_37)


        self.verticalLayout_40.addWidget(self.widget_106)


        self.horizontalLayout_165.addWidget(self.widget_103)

        self.widget_107 = QWidget(self.widget_102)
        self.widget_107.setObjectName(u"widget_107")
        self.verticalLayout_41 = QVBoxLayout(self.widget_107)
        self.verticalLayout_41.setSpacing(0)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.verticalLayout_41.setContentsMargins(0, 0, 0, 0)
        self.widget_108 = QWidget(self.widget_107)
        self.widget_108.setObjectName(u"widget_108")
        self.horizontalLayout_169 = QHBoxLayout(self.widget_108)
        self.horizontalLayout_169.setObjectName(u"horizontalLayout_169")
        self.label_38 = QLabel(self.widget_108)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_169.addWidget(self.label_38)


        self.verticalLayout_41.addWidget(self.widget_108)

        self.widget_109 = QWidget(self.widget_107)
        self.widget_109.setObjectName(u"widget_109")
        self.horizontalLayout_170 = QHBoxLayout(self.widget_109)
        self.horizontalLayout_170.setObjectName(u"horizontalLayout_170")
        self.label_39 = QLabel(self.widget_109)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_170.addWidget(self.label_39)


        self.verticalLayout_41.addWidget(self.widget_109)

        self.widget_110 = QWidget(self.widget_107)
        self.widget_110.setObjectName(u"widget_110")
        self.horizontalLayout_171 = QHBoxLayout(self.widget_110)
        self.horizontalLayout_171.setObjectName(u"horizontalLayout_171")
        self.label_40 = QLabel(self.widget_110)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_171.addWidget(self.label_40)


        self.verticalLayout_41.addWidget(self.widget_110)


        self.horizontalLayout_165.addWidget(self.widget_107)


        self.verticalLayout_39.addWidget(self.widget_102)


        self.verticalLayout_38.addWidget(self.data3)

        self.widget_111 = QWidget(self.widget_100)
        self.widget_111.setObjectName(u"widget_111")
        self.verticalLayout_42 = QVBoxLayout(self.widget_111)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.frame_50 = QFrame(self.widget_111)
        self.frame_50.setObjectName(u"frame_50")
        self.frame_50.setFrameShape(QFrame.StyledPanel)
        self.frame_50.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_172 = QHBoxLayout(self.frame_50)
        self.horizontalLayout_172.setObjectName(u"horizontalLayout_172")
        self.pauseScan3 = QPushButton(self.frame_50)
        self.pauseScan3.setObjectName(u"pauseScan3")
        self.pauseScan3.setIcon(icon13)
        self.pauseScan3.setIconSize(QSize(24, 24))

        self.horizontalLayout_172.addWidget(self.pauseScan3)


        self.verticalLayout_42.addWidget(self.frame_50)

        self.frame_51 = QFrame(self.widget_111)
        self.frame_51.setObjectName(u"frame_51")
        self.frame_51.setFrameShape(QFrame.StyledPanel)
        self.frame_51.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_173 = QHBoxLayout(self.frame_51)
        self.horizontalLayout_173.setObjectName(u"horizontalLayout_173")
        self.endScan3 = QPushButton(self.frame_51)
        self.endScan3.setObjectName(u"endScan3")
        self.endScan3.setIcon(icon14)
        self.endScan3.setIconSize(QSize(24, 24))

        self.horizontalLayout_173.addWidget(self.endScan3)


        self.verticalLayout_42.addWidget(self.frame_51)


        self.verticalLayout_38.addWidget(self.widget_111)


        self.horizontalLayout_291.addWidget(self.widget_100)

        self.stackedWidget_4.addWidget(self.scanningProcessPage3)
        self.everythingLooksGood3 = QWidget()
        self.everythingLooksGood3.setObjectName(u"everythingLooksGood3")
        self.horizontalLayout_300 = QHBoxLayout(self.everythingLooksGood3)
        self.horizontalLayout_300.setObjectName(u"horizontalLayout_300")
        self.widget_200 = QWidget(self.everythingLooksGood3)
        self.widget_200.setObjectName(u"widget_200")
        self.verticalLayout_86 = QVBoxLayout(self.widget_200)
        self.verticalLayout_86.setSpacing(0)
        self.verticalLayout_86.setObjectName(u"verticalLayout_86")
        self.verticalLayout_86.setContentsMargins(0, 50, 0, 250)
        self.widget_201 = QWidget(self.widget_200)
        self.widget_201.setObjectName(u"widget_201")
        self.widget_201.setMinimumSize(QSize(0, 200))
        self.widget_201.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_87 = QVBoxLayout(self.widget_201)
        self.verticalLayout_87.setSpacing(0)
        self.verticalLayout_87.setObjectName(u"verticalLayout_87")
        self.verticalLayout_87.setContentsMargins(0, 0, 0, 0)
        self.widget_202 = QWidget(self.widget_201)
        self.widget_202.setObjectName(u"widget_202")
        self.horizontalLayout_292 = QHBoxLayout(self.widget_202)
        self.horizontalLayout_292.setSpacing(0)
        self.horizontalLayout_292.setObjectName(u"horizontalLayout_292")
        self.horizontalLayout_292.setContentsMargins(0, 0, 0, 0)
        self.frame_91 = QFrame(self.widget_202)
        self.frame_91.setObjectName(u"frame_91")
        self.frame_91.setFrameShape(QFrame.StyledPanel)
        self.frame_91.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_293 = QHBoxLayout(self.frame_91)
        self.horizontalLayout_293.setObjectName(u"horizontalLayout_293")
        self.label_68 = QLabel(self.frame_91)
        self.label_68.setObjectName(u"label_68")
        self.label_68.setMinimumSize(QSize(100, 100))
        self.label_68.setMaximumSize(QSize(100, 100))
        self.label_68.setPixmap(QPixmap(u":/images/resources/images/everythingLooksGood1.png"))
        self.label_68.setScaledContents(True)

        self.horizontalLayout_293.addWidget(self.label_68)


        self.horizontalLayout_292.addWidget(self.frame_91)


        self.verticalLayout_87.addWidget(self.widget_202)

        self.widget_203 = QWidget(self.widget_201)
        self.widget_203.setObjectName(u"widget_203")
        self.verticalLayout_88 = QVBoxLayout(self.widget_203)
        self.verticalLayout_88.setSpacing(0)
        self.verticalLayout_88.setObjectName(u"verticalLayout_88")
        self.verticalLayout_88.setContentsMargins(0, 0, 0, 0)
        self.widget_204 = QWidget(self.widget_203)
        self.widget_204.setObjectName(u"widget_204")
        self.horizontalLayout_294 = QHBoxLayout(self.widget_204)
        self.horizontalLayout_294.setSpacing(0)
        self.horizontalLayout_294.setObjectName(u"horizontalLayout_294")
        self.horizontalLayout_294.setContentsMargins(0, 0, 0, 0)
        self.frame_92 = QFrame(self.widget_204)
        self.frame_92.setObjectName(u"frame_92")
        self.frame_92.setFrameShape(QFrame.StyledPanel)
        self.frame_92.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_295 = QHBoxLayout(self.frame_92)
        self.horizontalLayout_295.setSpacing(0)
        self.horizontalLayout_295.setObjectName(u"horizontalLayout_295")
        self.horizontalLayout_295.setContentsMargins(0, 0, 0, 0)
        self.EveryThingLooksGoodLabel3 = QLabel(self.frame_92)
        self.EveryThingLooksGoodLabel3.setObjectName(u"EveryThingLooksGoodLabel3")
        self.EveryThingLooksGoodLabel3.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_295.addWidget(self.EveryThingLooksGoodLabel3)


        self.horizontalLayout_294.addWidget(self.frame_92)


        self.verticalLayout_88.addWidget(self.widget_204)

        self.widget_205 = QWidget(self.widget_203)
        self.widget_205.setObjectName(u"widget_205")
        self.horizontalLayout_296 = QHBoxLayout(self.widget_205)
        self.horizontalLayout_296.setSpacing(0)
        self.horizontalLayout_296.setObjectName(u"horizontalLayout_296")
        self.horizontalLayout_296.setContentsMargins(0, 0, 0, 0)
        self.frame_93 = QFrame(self.widget_205)
        self.frame_93.setObjectName(u"frame_93")
        self.frame_93.setFrameShape(QFrame.StyledPanel)
        self.frame_93.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_297 = QHBoxLayout(self.frame_93)
        self.horizontalLayout_297.setSpacing(0)
        self.horizontalLayout_297.setObjectName(u"horizontalLayout_297")
        self.horizontalLayout_297.setContentsMargins(0, 0, 0, 0)
        self.label_69 = QLabel(self.frame_93)
        self.label_69.setObjectName(u"label_69")
        self.label_69.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_297.addWidget(self.label_69)


        self.horizontalLayout_296.addWidget(self.frame_93)


        self.verticalLayout_88.addWidget(self.widget_205)


        self.verticalLayout_87.addWidget(self.widget_203)


        self.verticalLayout_86.addWidget(self.widget_201, 0, Qt.AlignTop)

        self.widget_206 = QWidget(self.widget_200)
        self.widget_206.setObjectName(u"widget_206")
        sizePolicy.setHeightForWidth(self.widget_206.sizePolicy().hasHeightForWidth())
        self.widget_206.setSizePolicy(sizePolicy)
        self.verticalLayout_89 = QVBoxLayout(self.widget_206)
        self.verticalLayout_89.setSpacing(0)
        self.verticalLayout_89.setObjectName(u"verticalLayout_89")
        self.verticalLayout_89.setContentsMargins(0, 0, 0, 0)
        self.frame_94 = QFrame(self.widget_206)
        self.frame_94.setObjectName(u"frame_94")
        self.frame_94.setFrameShape(QFrame.StyledPanel)
        self.frame_94.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_298 = QHBoxLayout(self.frame_94)
        self.horizontalLayout_298.setObjectName(u"horizontalLayout_298")
        self.pushButton_10 = QPushButton(self.frame_94)
        self.pushButton_10.setObjectName(u"pushButton_10")
        self.pushButton_10.setIcon(icon15)
        self.pushButton_10.setIconSize(QSize(24, 24))

        self.horizontalLayout_298.addWidget(self.pushButton_10)


        self.verticalLayout_89.addWidget(self.frame_94)

        self.frame_95 = QFrame(self.widget_206)
        self.frame_95.setObjectName(u"frame_95")
        self.frame_95.setFrameShape(QFrame.StyledPanel)
        self.frame_95.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_299 = QHBoxLayout(self.frame_95)
        self.horizontalLayout_299.setObjectName(u"horizontalLayout_299")
        self.pushButton_11 = QPushButton(self.frame_95)
        self.pushButton_11.setObjectName(u"pushButton_11")
        self.pushButton_11.setIcon(icon15)
        self.pushButton_11.setIconSize(QSize(24, 24))

        self.horizontalLayout_299.addWidget(self.pushButton_11)


        self.verticalLayout_89.addWidget(self.frame_95)


        self.verticalLayout_86.addWidget(self.widget_206)


        self.horizontalLayout_300.addWidget(self.widget_200)

        self.stackedWidget_4.addWidget(self.everythingLooksGood3)
        self.DangerPage3 = QWidget()
        self.DangerPage3.setObjectName(u"DangerPage3")
        self.horizontalLayout_311 = QHBoxLayout(self.DangerPage3)
        self.horizontalLayout_311.setObjectName(u"horizontalLayout_311")
        self.widget_207 = QWidget(self.DangerPage3)
        self.widget_207.setObjectName(u"widget_207")
        self.verticalLayout_90 = QVBoxLayout(self.widget_207)
        self.verticalLayout_90.setSpacing(0)
        self.verticalLayout_90.setObjectName(u"verticalLayout_90")
        self.verticalLayout_90.setContentsMargins(0, 50, 0, 250)
        self.widget_208 = QWidget(self.widget_207)
        self.widget_208.setObjectName(u"widget_208")
        self.widget_208.setMinimumSize(QSize(0, 200))
        self.widget_208.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_91 = QVBoxLayout(self.widget_208)
        self.verticalLayout_91.setSpacing(0)
        self.verticalLayout_91.setObjectName(u"verticalLayout_91")
        self.verticalLayout_91.setContentsMargins(0, 0, 0, 0)
        self.widget_209 = QWidget(self.widget_208)
        self.widget_209.setObjectName(u"widget_209")
        self.horizontalLayout_301 = QHBoxLayout(self.widget_209)
        self.horizontalLayout_301.setSpacing(0)
        self.horizontalLayout_301.setObjectName(u"horizontalLayout_301")
        self.horizontalLayout_301.setContentsMargins(0, 0, 0, 0)
        self.frame_96 = QFrame(self.widget_209)
        self.frame_96.setObjectName(u"frame_96")
        self.frame_96.setFrameShape(QFrame.StyledPanel)
        self.frame_96.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_302 = QHBoxLayout(self.frame_96)
        self.horizontalLayout_302.setObjectName(u"horizontalLayout_302")
        self.label_70 = QLabel(self.frame_96)
        self.label_70.setObjectName(u"label_70")
        self.label_70.setMinimumSize(QSize(100, 100))
        self.label_70.setMaximumSize(QSize(100, 100))
        self.label_70.setPixmap(QPixmap(u":/images/resources/images/threatFound.png"))
        self.label_70.setScaledContents(True)

        self.horizontalLayout_302.addWidget(self.label_70)


        self.horizontalLayout_301.addWidget(self.frame_96)


        self.verticalLayout_91.addWidget(self.widget_209)

        self.widget_210 = QWidget(self.widget_208)
        self.widget_210.setObjectName(u"widget_210")
        self.verticalLayout_92 = QVBoxLayout(self.widget_210)
        self.verticalLayout_92.setSpacing(0)
        self.verticalLayout_92.setObjectName(u"verticalLayout_92")
        self.verticalLayout_92.setContentsMargins(0, 0, 0, 0)
        self.widget_211 = QWidget(self.widget_210)
        self.widget_211.setObjectName(u"widget_211")
        self.horizontalLayout_303 = QHBoxLayout(self.widget_211)
        self.horizontalLayout_303.setSpacing(0)
        self.horizontalLayout_303.setObjectName(u"horizontalLayout_303")
        self.horizontalLayout_303.setContentsMargins(0, 0, 0, 0)
        self.frame_97 = QFrame(self.widget_211)
        self.frame_97.setObjectName(u"frame_97")
        self.frame_97.setFrameShape(QFrame.StyledPanel)
        self.frame_97.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_304 = QHBoxLayout(self.frame_97)
        self.horizontalLayout_304.setSpacing(0)
        self.horizontalLayout_304.setObjectName(u"horizontalLayout_304")
        self.horizontalLayout_304.setContentsMargins(0, 0, 0, 0)
        self.DangerLabel3 = QLabel(self.frame_97)
        self.DangerLabel3.setObjectName(u"DangerLabel3")
        self.DangerLabel3.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_304.addWidget(self.DangerLabel3)


        self.horizontalLayout_303.addWidget(self.frame_97)


        self.verticalLayout_92.addWidget(self.widget_211)

        self.widget_212 = QWidget(self.widget_210)
        self.widget_212.setObjectName(u"widget_212")
        self.horizontalLayout_305 = QHBoxLayout(self.widget_212)
        self.horizontalLayout_305.setSpacing(0)
        self.horizontalLayout_305.setObjectName(u"horizontalLayout_305")
        self.horizontalLayout_305.setContentsMargins(0, 0, 0, 0)
        self.frame_98 = QFrame(self.widget_212)
        self.frame_98.setObjectName(u"frame_98")
        self.frame_98.setFrameShape(QFrame.StyledPanel)
        self.frame_98.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_306 = QHBoxLayout(self.frame_98)
        self.horizontalLayout_306.setSpacing(0)
        self.horizontalLayout_306.setObjectName(u"horizontalLayout_306")
        self.horizontalLayout_306.setContentsMargins(0, 0, 0, 0)
        self.label_71 = QLabel(self.frame_98)
        self.label_71.setObjectName(u"label_71")
        self.label_71.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_306.addWidget(self.label_71)


        self.horizontalLayout_305.addWidget(self.frame_98)


        self.verticalLayout_92.addWidget(self.widget_212)


        self.verticalLayout_91.addWidget(self.widget_210)


        self.verticalLayout_90.addWidget(self.widget_208, 0, Qt.AlignTop)

        self.widget_213 = QWidget(self.widget_207)
        self.widget_213.setObjectName(u"widget_213")
        sizePolicy.setHeightForWidth(self.widget_213.sizePolicy().hasHeightForWidth())
        self.widget_213.setSizePolicy(sizePolicy)
        self.verticalLayout_93 = QVBoxLayout(self.widget_213)
        self.verticalLayout_93.setSpacing(0)
        self.verticalLayout_93.setObjectName(u"verticalLayout_93")
        self.verticalLayout_93.setContentsMargins(0, 0, 0, 0)
        self.widget_214 = QWidget(self.widget_213)
        self.widget_214.setObjectName(u"widget_214")
        self.horizontalLayout_307 = QHBoxLayout(self.widget_214)
        self.horizontalLayout_307.setSpacing(0)
        self.horizontalLayout_307.setObjectName(u"horizontalLayout_307")
        self.horizontalLayout_307.setContentsMargins(0, 0, 0, 0)
        self.frame_99 = QFrame(self.widget_214)
        self.frame_99.setObjectName(u"frame_99")
        self.frame_99.setFrameShape(QFrame.StyledPanel)
        self.frame_99.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_308 = QHBoxLayout(self.frame_99)
        self.horizontalLayout_308.setObjectName(u"horizontalLayout_308")
        self.pushButton_12 = QPushButton(self.frame_99)
        self.pushButton_12.setObjectName(u"pushButton_12")
        self.pushButton_12.setIcon(icon8)
        self.pushButton_12.setIconSize(QSize(24, 24))

        self.horizontalLayout_308.addWidget(self.pushButton_12)


        self.horizontalLayout_307.addWidget(self.frame_99)


        self.verticalLayout_93.addWidget(self.widget_214)

        self.widget_215 = QWidget(self.widget_213)
        self.widget_215.setObjectName(u"widget_215")
        self.horizontalLayout_309 = QHBoxLayout(self.widget_215)
        self.horizontalLayout_309.setSpacing(0)
        self.horizontalLayout_309.setObjectName(u"horizontalLayout_309")
        self.horizontalLayout_309.setContentsMargins(0, 0, 0, 0)
        self.frame_100 = QFrame(self.widget_215)
        self.frame_100.setObjectName(u"frame_100")
        self.frame_100.setFrameShape(QFrame.StyledPanel)
        self.frame_100.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_310 = QHBoxLayout(self.frame_100)
        self.horizontalLayout_310.setObjectName(u"horizontalLayout_310")
        self.pushButton_13 = QPushButton(self.frame_100)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setIcon(icon15)
        self.pushButton_13.setIconSize(QSize(24, 24))

        self.horizontalLayout_310.addWidget(self.pushButton_13)


        self.horizontalLayout_309.addWidget(self.frame_100)


        self.verticalLayout_93.addWidget(self.widget_215)


        self.verticalLayout_90.addWidget(self.widget_213)


        self.horizontalLayout_311.addWidget(self.widget_207)

        self.stackedWidget_4.addWidget(self.DangerPage3)

        self.verticalLayout_37.addWidget(self.stackedWidget_4)


        self.horizontalLayout_161.addWidget(self.left3)


        self.horizontalLayout_160.addWidget(self.widget_99)

        self.widget_112 = QWidget(self.widget_98)
        self.widget_112.setObjectName(u"widget_112")
        self.horizontalLayout_174 = QHBoxLayout(self.widget_112)
        self.horizontalLayout_174.setObjectName(u"horizontalLayout_174")
        self.right3 = QWidget(self.widget_112)
        self.right3.setObjectName(u"right3")
        self.right3.setMinimumSize(QSize(453, 0))
        self.right3.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_43 = QVBoxLayout(self.right3)
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.widget_113 = QWidget(self.right3)
        self.widget_113.setObjectName(u"widget_113")
        self.widget_113.setMinimumSize(QSize(0, 135))
        self.widget_113.setMaximumSize(QSize(16777215, 135))
        self.verticalLayout_44 = QVBoxLayout(self.widget_113)
        self.verticalLayout_44.setSpacing(11)
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.verticalLayout_44.setContentsMargins(11, 11, 11, 11)
        self.widget_114 = QWidget(self.widget_113)
        self.widget_114.setObjectName(u"widget_114")
        self.horizontalLayout_175 = QHBoxLayout(self.widget_114)
        self.horizontalLayout_175.setSpacing(0)
        self.horizontalLayout_175.setObjectName(u"horizontalLayout_175")
        self.horizontalLayout_175.setContentsMargins(0, 0, 0, 0)
        self.frame_52 = QFrame(self.widget_114)
        self.frame_52.setObjectName(u"frame_52")
        self.frame_52.setFrameShape(QFrame.StyledPanel)
        self.frame_52.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_176 = QHBoxLayout(self.frame_52)
        self.horizontalLayout_176.setSpacing(0)
        self.horizontalLayout_176.setObjectName(u"horizontalLayout_176")
        self.horizontalLayout_176.setContentsMargins(0, 0, 0, 0)
        self.pageHeading3 = QLabel(self.frame_52)
        self.pageHeading3.setObjectName(u"pageHeading3")

        self.horizontalLayout_176.addWidget(self.pageHeading3)


        self.horizontalLayout_175.addWidget(self.frame_52)


        self.verticalLayout_44.addWidget(self.widget_114)

        self.widget_115 = QWidget(self.widget_113)
        self.widget_115.setObjectName(u"widget_115")
        self.horizontalLayout_177 = QHBoxLayout(self.widget_115)
        self.horizontalLayout_177.setSpacing(0)
        self.horizontalLayout_177.setObjectName(u"horizontalLayout_177")
        self.horizontalLayout_177.setContentsMargins(0, 0, 0, 0)
        self.frame_53 = QFrame(self.widget_115)
        self.frame_53.setObjectName(u"frame_53")
        self.frame_53.setFrameShape(QFrame.StyledPanel)
        self.frame_53.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_178 = QHBoxLayout(self.frame_53)
        self.horizontalLayout_178.setSpacing(0)
        self.horizontalLayout_178.setObjectName(u"horizontalLayout_178")
        self.horizontalLayout_178.setContentsMargins(0, 0, 0, 0)
        self.label_41 = QLabel(self.frame_53)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setStyleSheet(u"")
        self.label_41.setWordWrap(True)

        self.horizontalLayout_178.addWidget(self.label_41)


        self.horizontalLayout_177.addWidget(self.frame_53)


        self.verticalLayout_44.addWidget(self.widget_115)


        self.verticalLayout_43.addWidget(self.widget_113)

        self.widget_116 = QWidget(self.right3)
        self.widget_116.setObjectName(u"widget_116")
        self.widget_116.setMinimumSize(QSize(0, 70))
        self.widget_116.setMaximumSize(QSize(16777215, 70))
        self.verticalLayout_45 = QVBoxLayout(self.widget_116)
        self.verticalLayout_45.setSpacing(0)
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.verticalLayout_45.setContentsMargins(11, 0, 11, 0)
        self.frame_54 = QFrame(self.widget_116)
        self.frame_54.setObjectName(u"frame_54")
        self.frame_54.setFrameShape(QFrame.StyledPanel)
        self.frame_54.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_179 = QHBoxLayout(self.frame_54)
        self.horizontalLayout_179.setObjectName(u"horizontalLayout_179")
        self.scanPage3 = QPushButton(self.frame_54)
        self.scanPage3.setObjectName(u"scanPage3")
        self.scanPage3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_179.addWidget(self.scanPage3)


        self.verticalLayout_45.addWidget(self.frame_54)


        self.verticalLayout_43.addWidget(self.widget_116)

        self.widget_117 = QWidget(self.right3)
        self.widget_117.setObjectName(u"widget_117")

        self.verticalLayout_43.addWidget(self.widget_117)


        self.horizontalLayout_174.addWidget(self.right3)


        self.horizontalLayout_160.addWidget(self.widget_112)


        self.horizontalLayout_159.addWidget(self.widget_98, 0, Qt.AlignTop)


        self.horizontalLayout_158.addWidget(self.centerContent4)


        self.horizontalLayout_180.addWidget(self.ScanFilePageSubContainer)

        self.scrollArea_4.setWidget(self.scrollAreaWidgetContents_4)

        self.horizontalLayout_157.addWidget(self.scrollArea_4)

        self.stackedWidget.addWidget(self.ScanFilePage)
        self.JunkFileRemoverPage = QWidget()
        self.JunkFileRemoverPage.setObjectName(u"JunkFileRemoverPage")
        self.horizontalLayout_181 = QHBoxLayout(self.JunkFileRemoverPage)
        self.horizontalLayout_181.setSpacing(0)
        self.horizontalLayout_181.setObjectName(u"horizontalLayout_181")
        self.horizontalLayout_181.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_5 = QScrollArea(self.JunkFileRemoverPage)
        self.scrollArea_5.setObjectName(u"scrollArea_5")
        self.scrollArea_5.setWidgetResizable(True)
        self.scrollAreaWidgetContents_5 = QWidget()
        self.scrollAreaWidgetContents_5.setObjectName(u"scrollAreaWidgetContents_5")
        self.scrollAreaWidgetContents_5.setGeometry(QRect(0, 0, 950, 1000))
        self.horizontalLayout_204 = QHBoxLayout(self.scrollAreaWidgetContents_5)
        self.horizontalLayout_204.setSpacing(0)
        self.horizontalLayout_204.setObjectName(u"horizontalLayout_204")
        self.horizontalLayout_204.setContentsMargins(0, 0, 0, 0)
        self.JunkFileRemoverSubContainer = QWidget(self.scrollAreaWidgetContents_5)
        self.JunkFileRemoverSubContainer.setObjectName(u"JunkFileRemoverSubContainer")
        self.horizontalLayout_182 = QHBoxLayout(self.JunkFileRemoverSubContainer)
        self.horizontalLayout_182.setSpacing(0)
        self.horizontalLayout_182.setObjectName(u"horizontalLayout_182")
        self.horizontalLayout_182.setContentsMargins(0, 0, 0, 0)
        self.centerContent5 = QWidget(self.JunkFileRemoverSubContainer)
        self.centerContent5.setObjectName(u"centerContent5")
        self.centerContent5.setMinimumSize(QSize(950, 1000))
        self.centerContent5.setMaximumSize(QSize(950, 16777215))
        self.horizontalLayout_183 = QHBoxLayout(self.centerContent5)
        self.horizontalLayout_183.setSpacing(0)
        self.horizontalLayout_183.setObjectName(u"horizontalLayout_183")
        self.horizontalLayout_183.setContentsMargins(0, 50, 0, 0)
        self.widget_118 = QWidget(self.centerContent5)
        self.widget_118.setObjectName(u"widget_118")
        self.widget_118.setMinimumSize(QSize(0, 700))
        self.widget_118.setMaximumSize(QSize(16777215, 700))
        self.horizontalLayout_184 = QHBoxLayout(self.widget_118)
        self.horizontalLayout_184.setSpacing(0)
        self.horizontalLayout_184.setObjectName(u"horizontalLayout_184")
        self.horizontalLayout_184.setContentsMargins(0, 0, 0, 0)
        self.widget_119 = QWidget(self.widget_118)
        self.widget_119.setObjectName(u"widget_119")
        self.horizontalLayout_185 = QHBoxLayout(self.widget_119)
        self.horizontalLayout_185.setObjectName(u"horizontalLayout_185")
        self.left4 = QWidget(self.widget_119)
        self.left4.setObjectName(u"left4")
        self.left4.setMinimumSize(QSize(453, 0))
        self.left4.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_46 = QVBoxLayout(self.left4)
        self.verticalLayout_46.setSpacing(0)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")
        self.verticalLayout_46.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_5 = QStackedWidget(self.left4)
        self.stackedWidget_5.setObjectName(u"stackedWidget_5")
        self.junkFileRemoverPage1 = QWidget()
        self.junkFileRemoverPage1.setObjectName(u"junkFileRemoverPage1")
        self.horizontalLayout_312 = QHBoxLayout(self.junkFileRemoverPage1)
        self.horizontalLayout_312.setObjectName(u"horizontalLayout_312")
        self.widget_120 = QWidget(self.junkFileRemoverPage1)
        self.widget_120.setObjectName(u"widget_120")
        self.widget_120.setMinimumSize(QSize(0, 600))
        self.widget_120.setMaximumSize(QSize(16777215, 600))
        self.verticalLayout_47 = QVBoxLayout(self.widget_120)
        self.verticalLayout_47.setSpacing(0)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.verticalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.widget_121 = QWidget(self.widget_120)
        self.widget_121.setObjectName(u"widget_121")
        self.horizontalLayout_186 = QHBoxLayout(self.widget_121)
        self.horizontalLayout_186.setSpacing(0)
        self.horizontalLayout_186.setObjectName(u"horizontalLayout_186")
        self.horizontalLayout_186.setContentsMargins(0, 0, 0, 0)
        self.frame_55 = QFrame(self.widget_121)
        self.frame_55.setObjectName(u"frame_55")
        self.frame_55.setFrameShape(QFrame.StyledPanel)
        self.frame_55.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_187 = QHBoxLayout(self.frame_55)
        self.horizontalLayout_187.setObjectName(u"horizontalLayout_187")
        self.circle4 = QFrame(self.frame_55)
        self.circle4.setObjectName(u"circle4")
        self.circle4.setMinimumSize(QSize(150, 150))
        self.circle4.setMaximumSize(QSize(150, 150))
        self.circle4.setFrameShape(QFrame.StyledPanel)
        self.circle4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_188 = QHBoxLayout(self.circle4)
        self.horizontalLayout_188.setObjectName(u"horizontalLayout_188")
        self.percent4 = QLabel(self.circle4)
        self.percent4.setObjectName(u"percent4")
        self.percent4.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_188.addWidget(self.percent4)


        self.horizontalLayout_187.addWidget(self.circle4)


        self.horizontalLayout_186.addWidget(self.frame_55)


        self.verticalLayout_47.addWidget(self.widget_121)

        self.data4 = QWidget(self.widget_120)
        self.data4.setObjectName(u"data4")
        self.verticalLayout_48 = QVBoxLayout(self.data4)
        self.verticalLayout_48.setSpacing(0)
        self.verticalLayout_48.setObjectName(u"verticalLayout_48")
        self.verticalLayout_48.setContentsMargins(30, 0, 30, 0)
        self.widget_122 = QWidget(self.data4)
        self.widget_122.setObjectName(u"widget_122")
        self.horizontalLayout_189 = QHBoxLayout(self.widget_122)
        self.horizontalLayout_189.setSpacing(0)
        self.horizontalLayout_189.setObjectName(u"horizontalLayout_189")
        self.horizontalLayout_189.setContentsMargins(0, 0, 0, 0)
        self.widget_123 = QWidget(self.widget_122)
        self.widget_123.setObjectName(u"widget_123")
        self.verticalLayout_49 = QVBoxLayout(self.widget_123)
        self.verticalLayout_49.setSpacing(0)
        self.verticalLayout_49.setObjectName(u"verticalLayout_49")
        self.verticalLayout_49.setContentsMargins(0, 0, 0, 0)
        self.widget_124 = QWidget(self.widget_123)
        self.widget_124.setObjectName(u"widget_124")
        self.horizontalLayout_190 = QHBoxLayout(self.widget_124)
        self.horizontalLayout_190.setObjectName(u"horizontalLayout_190")
        self.label_42 = QLabel(self.widget_124)
        self.label_42.setObjectName(u"label_42")

        self.horizontalLayout_190.addWidget(self.label_42)


        self.verticalLayout_49.addWidget(self.widget_124)

        self.widget_125 = QWidget(self.widget_123)
        self.widget_125.setObjectName(u"widget_125")
        self.horizontalLayout_191 = QHBoxLayout(self.widget_125)
        self.horizontalLayout_191.setObjectName(u"horizontalLayout_191")
        self.label_43 = QLabel(self.widget_125)
        self.label_43.setObjectName(u"label_43")

        self.horizontalLayout_191.addWidget(self.label_43)


        self.verticalLayout_49.addWidget(self.widget_125)

        self.widget_126 = QWidget(self.widget_123)
        self.widget_126.setObjectName(u"widget_126")
        self.horizontalLayout_192 = QHBoxLayout(self.widget_126)
        self.horizontalLayout_192.setObjectName(u"horizontalLayout_192")
        self.label_44 = QLabel(self.widget_126)
        self.label_44.setObjectName(u"label_44")

        self.horizontalLayout_192.addWidget(self.label_44)


        self.verticalLayout_49.addWidget(self.widget_126)


        self.horizontalLayout_189.addWidget(self.widget_123)

        self.widget_127 = QWidget(self.widget_122)
        self.widget_127.setObjectName(u"widget_127")
        self.verticalLayout_50 = QVBoxLayout(self.widget_127)
        self.verticalLayout_50.setSpacing(0)
        self.verticalLayout_50.setObjectName(u"verticalLayout_50")
        self.verticalLayout_50.setContentsMargins(0, 0, 0, 0)
        self.widget_128 = QWidget(self.widget_127)
        self.widget_128.setObjectName(u"widget_128")
        self.horizontalLayout_193 = QHBoxLayout(self.widget_128)
        self.horizontalLayout_193.setObjectName(u"horizontalLayout_193")
        self.label_45 = QLabel(self.widget_128)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_193.addWidget(self.label_45)


        self.verticalLayout_50.addWidget(self.widget_128)

        self.widget_129 = QWidget(self.widget_127)
        self.widget_129.setObjectName(u"widget_129")
        self.horizontalLayout_194 = QHBoxLayout(self.widget_129)
        self.horizontalLayout_194.setObjectName(u"horizontalLayout_194")
        self.label_46 = QLabel(self.widget_129)
        self.label_46.setObjectName(u"label_46")
        self.label_46.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_194.addWidget(self.label_46)


        self.verticalLayout_50.addWidget(self.widget_129)

        self.widget_130 = QWidget(self.widget_127)
        self.widget_130.setObjectName(u"widget_130")
        self.horizontalLayout_195 = QHBoxLayout(self.widget_130)
        self.horizontalLayout_195.setObjectName(u"horizontalLayout_195")
        self.label_47 = QLabel(self.widget_130)
        self.label_47.setObjectName(u"label_47")
        self.label_47.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_195.addWidget(self.label_47)


        self.verticalLayout_50.addWidget(self.widget_130)


        self.horizontalLayout_189.addWidget(self.widget_127)


        self.verticalLayout_48.addWidget(self.widget_122)


        self.verticalLayout_47.addWidget(self.data4)

        self.widget_131 = QWidget(self.widget_120)
        self.widget_131.setObjectName(u"widget_131")
        self.verticalLayout_51 = QVBoxLayout(self.widget_131)
        self.verticalLayout_51.setObjectName(u"verticalLayout_51")
        self.frame_56 = QFrame(self.widget_131)
        self.frame_56.setObjectName(u"frame_56")
        self.frame_56.setFrameShape(QFrame.StyledPanel)
        self.frame_56.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_196 = QHBoxLayout(self.frame_56)
        self.horizontalLayout_196.setObjectName(u"horizontalLayout_196")
        self.pauseScan4 = QPushButton(self.frame_56)
        self.pauseScan4.setObjectName(u"pauseScan4")
        icon16 = QIcon()
        icon16.addFile(u":/FontAwesome/resources/FontAwesome/broom.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pauseScan4.setIcon(icon16)
        self.pauseScan4.setIconSize(QSize(24, 24))

        self.horizontalLayout_196.addWidget(self.pauseScan4)


        self.verticalLayout_51.addWidget(self.frame_56)


        self.verticalLayout_47.addWidget(self.widget_131)


        self.horizontalLayout_312.addWidget(self.widget_120)

        self.stackedWidget_5.addWidget(self.junkFileRemoverPage1)
        self.JunkFileRemoverPage2 = QWidget()
        self.JunkFileRemoverPage2.setObjectName(u"JunkFileRemoverPage2")
        self.horizontalLayout_313 = QHBoxLayout(self.JunkFileRemoverPage2)
        self.horizontalLayout_313.setObjectName(u"horizontalLayout_313")
        self.widget_216 = QWidget(self.JunkFileRemoverPage2)
        self.widget_216.setObjectName(u"widget_216")
        self.verticalLayout_94 = QVBoxLayout(self.widget_216)
        self.verticalLayout_94.setSpacing(50)
        self.verticalLayout_94.setObjectName(u"verticalLayout_94")
        self.verticalLayout_94.setContentsMargins(0, 50, 0, 250)
        self.widget_217 = QWidget(self.widget_216)
        self.widget_217.setObjectName(u"widget_217")
        self.widget_217.setMinimumSize(QSize(0, 150))
        self.widget_217.setMaximumSize(QSize(16777215, 150))
        self.verticalLayout_95 = QVBoxLayout(self.widget_217)
        self.verticalLayout_95.setSpacing(0)
        self.verticalLayout_95.setObjectName(u"verticalLayout_95")
        self.verticalLayout_95.setContentsMargins(0, 0, 0, 0)
        self.widget_219 = QWidget(self.widget_217)
        self.widget_219.setObjectName(u"widget_219")
        self.horizontalLayout_314 = QHBoxLayout(self.widget_219)
        self.horizontalLayout_314.setObjectName(u"horizontalLayout_314")
        self.horizontalLayout_314.setContentsMargins(0, 0, 0, 0)
        self.frame_101 = QFrame(self.widget_219)
        self.frame_101.setObjectName(u"frame_101")
        self.frame_101.setFrameShape(QFrame.StyledPanel)
        self.frame_101.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_315 = QHBoxLayout(self.frame_101)
        self.horizontalLayout_315.setSpacing(0)
        self.horizontalLayout_315.setObjectName(u"horizontalLayout_315")
        self.horizontalLayout_315.setContentsMargins(0, 0, 0, 0)
        self.label_72 = QLabel(self.frame_101)
        self.label_72.setObjectName(u"label_72")
        self.label_72.setMinimumSize(QSize(100, 100))
        self.label_72.setMaximumSize(QSize(100, 100))
        self.label_72.setPixmap(QPixmap(u":/images/resources/images/cleaner.png"))
        self.label_72.setScaledContents(True)
        self.label_72.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_315.addWidget(self.label_72)


        self.horizontalLayout_314.addWidget(self.frame_101)


        self.verticalLayout_95.addWidget(self.widget_219)

        self.widget_220 = QWidget(self.widget_217)
        self.widget_220.setObjectName(u"widget_220")
        self.horizontalLayout_316 = QHBoxLayout(self.widget_220)
        self.horizontalLayout_316.setSpacing(0)
        self.horizontalLayout_316.setObjectName(u"horizontalLayout_316")
        self.horizontalLayout_316.setContentsMargins(0, 0, 0, 0)
        self.frame_102 = QFrame(self.widget_220)
        self.frame_102.setObjectName(u"frame_102")
        self.frame_102.setFrameShape(QFrame.StyledPanel)
        self.frame_102.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_317 = QHBoxLayout(self.frame_102)
        self.horizontalLayout_317.setSpacing(0)
        self.horizontalLayout_317.setObjectName(u"horizontalLayout_317")
        self.horizontalLayout_317.setContentsMargins(0, 0, 0, 0)
        self.SuccessLabel4 = QLabel(self.frame_102)
        self.SuccessLabel4.setObjectName(u"SuccessLabel4")
        self.SuccessLabel4.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_317.addWidget(self.SuccessLabel4)


        self.horizontalLayout_316.addWidget(self.frame_102)


        self.verticalLayout_95.addWidget(self.widget_220)


        self.verticalLayout_94.addWidget(self.widget_217)

        self.widget_218 = QWidget(self.widget_216)
        self.widget_218.setObjectName(u"widget_218")
        sizePolicy.setHeightForWidth(self.widget_218.sizePolicy().hasHeightForWidth())
        self.widget_218.setSizePolicy(sizePolicy)
        self.verticalLayout_96 = QVBoxLayout(self.widget_218)
        self.verticalLayout_96.setSpacing(0)
        self.verticalLayout_96.setObjectName(u"verticalLayout_96")
        self.verticalLayout_96.setContentsMargins(0, 0, 0, 0)
        self.frame_103 = QFrame(self.widget_218)
        self.frame_103.setObjectName(u"frame_103")
        self.frame_103.setFrameShape(QFrame.StyledPanel)
        self.frame_103.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_318 = QHBoxLayout(self.frame_103)
        self.horizontalLayout_318.setObjectName(u"horizontalLayout_318")
        self.pushButton_14 = QPushButton(self.frame_103)
        self.pushButton_14.setObjectName(u"pushButton_14")
        self.pushButton_14.setIcon(icon15)
        self.pushButton_14.setIconSize(QSize(24, 24))

        self.horizontalLayout_318.addWidget(self.pushButton_14)


        self.verticalLayout_96.addWidget(self.frame_103)

        self.frame_104 = QFrame(self.widget_218)
        self.frame_104.setObjectName(u"frame_104")
        self.frame_104.setFrameShape(QFrame.StyledPanel)
        self.frame_104.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_319 = QHBoxLayout(self.frame_104)
        self.horizontalLayout_319.setObjectName(u"horizontalLayout_319")
        self.pushButton_15 = QPushButton(self.frame_104)
        self.pushButton_15.setObjectName(u"pushButton_15")
        self.pushButton_15.setIcon(icon15)
        self.pushButton_15.setIconSize(QSize(24, 24))

        self.horizontalLayout_319.addWidget(self.pushButton_15)


        self.verticalLayout_96.addWidget(self.frame_104)


        self.verticalLayout_94.addWidget(self.widget_218)


        self.horizontalLayout_313.addWidget(self.widget_216)

        self.stackedWidget_5.addWidget(self.JunkFileRemoverPage2)

        self.verticalLayout_46.addWidget(self.stackedWidget_5)


        self.horizontalLayout_185.addWidget(self.left4)


        self.horizontalLayout_184.addWidget(self.widget_119)

        self.widget_132 = QWidget(self.widget_118)
        self.widget_132.setObjectName(u"widget_132")
        self.horizontalLayout_198 = QHBoxLayout(self.widget_132)
        self.horizontalLayout_198.setObjectName(u"horizontalLayout_198")
        self.right4 = QWidget(self.widget_132)
        self.right4.setObjectName(u"right4")
        self.right4.setMinimumSize(QSize(453, 0))
        self.right4.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_52 = QVBoxLayout(self.right4)
        self.verticalLayout_52.setObjectName(u"verticalLayout_52")
        self.widget_133 = QWidget(self.right4)
        self.widget_133.setObjectName(u"widget_133")
        self.widget_133.setMinimumSize(QSize(0, 135))
        self.widget_133.setMaximumSize(QSize(16777215, 135))
        self.verticalLayout_53 = QVBoxLayout(self.widget_133)
        self.verticalLayout_53.setSpacing(11)
        self.verticalLayout_53.setObjectName(u"verticalLayout_53")
        self.verticalLayout_53.setContentsMargins(11, 11, 11, 11)
        self.widget_134 = QWidget(self.widget_133)
        self.widget_134.setObjectName(u"widget_134")
        self.horizontalLayout_199 = QHBoxLayout(self.widget_134)
        self.horizontalLayout_199.setSpacing(0)
        self.horizontalLayout_199.setObjectName(u"horizontalLayout_199")
        self.horizontalLayout_199.setContentsMargins(0, 0, 0, 0)
        self.frame_58 = QFrame(self.widget_134)
        self.frame_58.setObjectName(u"frame_58")
        self.frame_58.setFrameShape(QFrame.StyledPanel)
        self.frame_58.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_200 = QHBoxLayout(self.frame_58)
        self.horizontalLayout_200.setSpacing(0)
        self.horizontalLayout_200.setObjectName(u"horizontalLayout_200")
        self.horizontalLayout_200.setContentsMargins(0, 0, 0, 0)
        self.pageHeading4 = QLabel(self.frame_58)
        self.pageHeading4.setObjectName(u"pageHeading4")

        self.horizontalLayout_200.addWidget(self.pageHeading4)


        self.horizontalLayout_199.addWidget(self.frame_58)


        self.verticalLayout_53.addWidget(self.widget_134)

        self.widget_135 = QWidget(self.widget_133)
        self.widget_135.setObjectName(u"widget_135")
        self.horizontalLayout_201 = QHBoxLayout(self.widget_135)
        self.horizontalLayout_201.setSpacing(0)
        self.horizontalLayout_201.setObjectName(u"horizontalLayout_201")
        self.horizontalLayout_201.setContentsMargins(0, 0, 0, 0)
        self.frame_59 = QFrame(self.widget_135)
        self.frame_59.setObjectName(u"frame_59")
        self.frame_59.setFrameShape(QFrame.StyledPanel)
        self.frame_59.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_202 = QHBoxLayout(self.frame_59)
        self.horizontalLayout_202.setSpacing(0)
        self.horizontalLayout_202.setObjectName(u"horizontalLayout_202")
        self.horizontalLayout_202.setContentsMargins(0, 0, 0, 0)
        self.label_48 = QLabel(self.frame_59)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setStyleSheet(u"")
        self.label_48.setWordWrap(True)

        self.horizontalLayout_202.addWidget(self.label_48)


        self.horizontalLayout_201.addWidget(self.frame_59)


        self.verticalLayout_53.addWidget(self.widget_135)


        self.verticalLayout_52.addWidget(self.widget_133)

        self.widget_136 = QWidget(self.right4)
        self.widget_136.setObjectName(u"widget_136")
        self.widget_136.setMinimumSize(QSize(0, 70))
        self.widget_136.setMaximumSize(QSize(16777215, 70))
        self.verticalLayout_54 = QVBoxLayout(self.widget_136)
        self.verticalLayout_54.setSpacing(0)
        self.verticalLayout_54.setObjectName(u"verticalLayout_54")
        self.verticalLayout_54.setContentsMargins(11, 0, 11, 0)
        self.frame_60 = QFrame(self.widget_136)
        self.frame_60.setObjectName(u"frame_60")
        self.frame_60.setFrameShape(QFrame.StyledPanel)
        self.frame_60.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_203 = QHBoxLayout(self.frame_60)
        self.horizontalLayout_203.setObjectName(u"horizontalLayout_203")
        self.fetchJunkFilesBtn = QPushButton(self.frame_60)
        self.fetchJunkFilesBtn.setObjectName(u"fetchJunkFilesBtn")
        self.fetchJunkFilesBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_203.addWidget(self.fetchJunkFilesBtn)


        self.verticalLayout_54.addWidget(self.frame_60)


        self.verticalLayout_52.addWidget(self.widget_136)

        self.widget_137 = QWidget(self.right4)
        self.widget_137.setObjectName(u"widget_137")
        self.horizontalLayout_197 = QHBoxLayout(self.widget_137)
        self.horizontalLayout_197.setObjectName(u"horizontalLayout_197")
        self.widget_138 = QWidget(self.widget_137)
        self.widget_138.setObjectName(u"widget_138")
        self.horizontalLayout_205 = QHBoxLayout(self.widget_138)
        self.horizontalLayout_205.setSpacing(0)
        self.horizontalLayout_205.setObjectName(u"horizontalLayout_205")
        self.horizontalLayout_205.setContentsMargins(0, 0, 0, 0)
        self.label_49 = QLabel(self.widget_138)
        self.label_49.setObjectName(u"label_49")
        self.label_49.setWordWrap(True)

        self.horizontalLayout_205.addWidget(self.label_49, 0, Qt.AlignTop)


        self.horizontalLayout_197.addWidget(self.widget_138)


        self.verticalLayout_52.addWidget(self.widget_137)


        self.horizontalLayout_198.addWidget(self.right4)


        self.horizontalLayout_184.addWidget(self.widget_132)


        self.horizontalLayout_183.addWidget(self.widget_118, 0, Qt.AlignTop)


        self.horizontalLayout_182.addWidget(self.centerContent5)


        self.horizontalLayout_204.addWidget(self.JunkFileRemoverSubContainer)

        self.scrollArea_5.setWidget(self.scrollAreaWidgetContents_5)

        self.horizontalLayout_181.addWidget(self.scrollArea_5)

        self.stackedWidget.addWidget(self.JunkFileRemoverPage)
        self.RamBoosterPage = QWidget()
        self.RamBoosterPage.setObjectName(u"RamBoosterPage")
        self.horizontalLayout_206 = QHBoxLayout(self.RamBoosterPage)
        self.horizontalLayout_206.setSpacing(0)
        self.horizontalLayout_206.setObjectName(u"horizontalLayout_206")
        self.horizontalLayout_206.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_6 = QScrollArea(self.RamBoosterPage)
        self.scrollArea_6.setObjectName(u"scrollArea_6")
        self.scrollArea_6.setWidgetResizable(True)
        self.scrollAreaWidgetContents_6 = QWidget()
        self.scrollAreaWidgetContents_6.setObjectName(u"scrollAreaWidgetContents_6")
        self.scrollAreaWidgetContents_6.setGeometry(QRect(0, 0, 950, 1000))
        self.horizontalLayout_230 = QHBoxLayout(self.scrollAreaWidgetContents_6)
        self.horizontalLayout_230.setSpacing(0)
        self.horizontalLayout_230.setObjectName(u"horizontalLayout_230")
        self.horizontalLayout_230.setContentsMargins(0, 0, 0, 0)
        self.RamBoosterSubContainer = QWidget(self.scrollAreaWidgetContents_6)
        self.RamBoosterSubContainer.setObjectName(u"RamBoosterSubContainer")
        self.horizontalLayout_207 = QHBoxLayout(self.RamBoosterSubContainer)
        self.horizontalLayout_207.setSpacing(0)
        self.horizontalLayout_207.setObjectName(u"horizontalLayout_207")
        self.horizontalLayout_207.setContentsMargins(0, 0, 0, 0)
        self.centerContent6 = QWidget(self.RamBoosterSubContainer)
        self.centerContent6.setObjectName(u"centerContent6")
        self.centerContent6.setMinimumSize(QSize(950, 1000))
        self.centerContent6.setMaximumSize(QSize(950, 16777215))
        self.horizontalLayout_208 = QHBoxLayout(self.centerContent6)
        self.horizontalLayout_208.setSpacing(0)
        self.horizontalLayout_208.setObjectName(u"horizontalLayout_208")
        self.horizontalLayout_208.setContentsMargins(0, 50, 0, 0)
        self.widget_139 = QWidget(self.centerContent6)
        self.widget_139.setObjectName(u"widget_139")
        self.widget_139.setMinimumSize(QSize(0, 700))
        self.widget_139.setMaximumSize(QSize(16777215, 700))
        self.horizontalLayout_209 = QHBoxLayout(self.widget_139)
        self.horizontalLayout_209.setSpacing(0)
        self.horizontalLayout_209.setObjectName(u"horizontalLayout_209")
        self.horizontalLayout_209.setContentsMargins(0, 0, 0, 0)
        self.widget_140 = QWidget(self.widget_139)
        self.widget_140.setObjectName(u"widget_140")
        self.horizontalLayout_210 = QHBoxLayout(self.widget_140)
        self.horizontalLayout_210.setObjectName(u"horizontalLayout_210")
        self.left5 = QWidget(self.widget_140)
        self.left5.setObjectName(u"left5")
        self.left5.setMinimumSize(QSize(453, 0))
        self.left5.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_55 = QVBoxLayout(self.left5)
        self.verticalLayout_55.setSpacing(0)
        self.verticalLayout_55.setObjectName(u"verticalLayout_55")
        self.verticalLayout_55.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_6 = QStackedWidget(self.left5)
        self.stackedWidget_6.setObjectName(u"stackedWidget_6")
        self.RamBoosterPage1 = QWidget()
        self.RamBoosterPage1.setObjectName(u"RamBoosterPage1")
        self.horizontalLayout_320 = QHBoxLayout(self.RamBoosterPage1)
        self.horizontalLayout_320.setObjectName(u"horizontalLayout_320")
        self.widget_141 = QWidget(self.RamBoosterPage1)
        self.widget_141.setObjectName(u"widget_141")
        self.widget_141.setMinimumSize(QSize(0, 600))
        self.widget_141.setMaximumSize(QSize(16777215, 600))
        self.verticalLayout_56 = QVBoxLayout(self.widget_141)
        self.verticalLayout_56.setSpacing(0)
        self.verticalLayout_56.setObjectName(u"verticalLayout_56")
        self.verticalLayout_56.setContentsMargins(0, 0, 0, 0)
        self.widget_142 = QWidget(self.widget_141)
        self.widget_142.setObjectName(u"widget_142")
        self.horizontalLayout_211 = QHBoxLayout(self.widget_142)
        self.horizontalLayout_211.setSpacing(0)
        self.horizontalLayout_211.setObjectName(u"horizontalLayout_211")
        self.horizontalLayout_211.setContentsMargins(0, 0, 0, 0)
        self.frame_57 = QFrame(self.widget_142)
        self.frame_57.setObjectName(u"frame_57")
        self.frame_57.setFrameShape(QFrame.StyledPanel)
        self.frame_57.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_212 = QHBoxLayout(self.frame_57)
        self.horizontalLayout_212.setObjectName(u"horizontalLayout_212")
        self.circle5 = QFrame(self.frame_57)
        self.circle5.setObjectName(u"circle5")
        self.circle5.setMinimumSize(QSize(150, 150))
        self.circle5.setMaximumSize(QSize(150, 150))
        self.circle5.setFrameShape(QFrame.StyledPanel)
        self.circle5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_213 = QHBoxLayout(self.circle5)
        self.horizontalLayout_213.setObjectName(u"horizontalLayout_213")
        self.percent5 = QLabel(self.circle5)
        self.percent5.setObjectName(u"percent5")
        self.percent5.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_213.addWidget(self.percent5)


        self.horizontalLayout_212.addWidget(self.circle5)


        self.horizontalLayout_211.addWidget(self.frame_57)


        self.verticalLayout_56.addWidget(self.widget_142)

        self.data5 = QWidget(self.widget_141)
        self.data5.setObjectName(u"data5")
        self.verticalLayout_57 = QVBoxLayout(self.data5)
        self.verticalLayout_57.setSpacing(0)
        self.verticalLayout_57.setObjectName(u"verticalLayout_57")
        self.verticalLayout_57.setContentsMargins(30, 0, 30, 0)
        self.widget_143 = QWidget(self.data5)
        self.widget_143.setObjectName(u"widget_143")
        self.horizontalLayout_214 = QHBoxLayout(self.widget_143)
        self.horizontalLayout_214.setSpacing(0)
        self.horizontalLayout_214.setObjectName(u"horizontalLayout_214")
        self.horizontalLayout_214.setContentsMargins(0, 0, 0, 0)
        self.widget_144 = QWidget(self.widget_143)
        self.widget_144.setObjectName(u"widget_144")
        self.verticalLayout_58 = QVBoxLayout(self.widget_144)
        self.verticalLayout_58.setSpacing(0)
        self.verticalLayout_58.setObjectName(u"verticalLayout_58")
        self.verticalLayout_58.setContentsMargins(0, 0, 0, 0)
        self.widget_145 = QWidget(self.widget_144)
        self.widget_145.setObjectName(u"widget_145")
        self.horizontalLayout_215 = QHBoxLayout(self.widget_145)
        self.horizontalLayout_215.setObjectName(u"horizontalLayout_215")
        self.label_50 = QLabel(self.widget_145)
        self.label_50.setObjectName(u"label_50")

        self.horizontalLayout_215.addWidget(self.label_50)


        self.verticalLayout_58.addWidget(self.widget_145)

        self.widget_146 = QWidget(self.widget_144)
        self.widget_146.setObjectName(u"widget_146")
        self.horizontalLayout_216 = QHBoxLayout(self.widget_146)
        self.horizontalLayout_216.setObjectName(u"horizontalLayout_216")
        self.label_51 = QLabel(self.widget_146)
        self.label_51.setObjectName(u"label_51")

        self.horizontalLayout_216.addWidget(self.label_51)


        self.verticalLayout_58.addWidget(self.widget_146)


        self.horizontalLayout_214.addWidget(self.widget_144)

        self.widget_148 = QWidget(self.widget_143)
        self.widget_148.setObjectName(u"widget_148")
        self.verticalLayout_59 = QVBoxLayout(self.widget_148)
        self.verticalLayout_59.setSpacing(0)
        self.verticalLayout_59.setObjectName(u"verticalLayout_59")
        self.verticalLayout_59.setContentsMargins(0, 0, 0, 0)
        self.widget_149 = QWidget(self.widget_148)
        self.widget_149.setObjectName(u"widget_149")
        self.horizontalLayout_218 = QHBoxLayout(self.widget_149)
        self.horizontalLayout_218.setObjectName(u"horizontalLayout_218")
        self.label_53 = QLabel(self.widget_149)
        self.label_53.setObjectName(u"label_53")
        self.label_53.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_218.addWidget(self.label_53)


        self.verticalLayout_59.addWidget(self.widget_149)

        self.widget_150 = QWidget(self.widget_148)
        self.widget_150.setObjectName(u"widget_150")
        self.horizontalLayout_219 = QHBoxLayout(self.widget_150)
        self.horizontalLayout_219.setObjectName(u"horizontalLayout_219")
        self.label_54 = QLabel(self.widget_150)
        self.label_54.setObjectName(u"label_54")
        self.label_54.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.horizontalLayout_219.addWidget(self.label_54)


        self.verticalLayout_59.addWidget(self.widget_150)


        self.horizontalLayout_214.addWidget(self.widget_148)


        self.verticalLayout_57.addWidget(self.widget_143)


        self.verticalLayout_56.addWidget(self.data5)

        self.widget_152 = QWidget(self.widget_141)
        self.widget_152.setObjectName(u"widget_152")
        self.verticalLayout_60 = QVBoxLayout(self.widget_152)
        self.verticalLayout_60.setObjectName(u"verticalLayout_60")
        self.frame_61 = QFrame(self.widget_152)
        self.frame_61.setObjectName(u"frame_61")
        self.frame_61.setFrameShape(QFrame.StyledPanel)
        self.frame_61.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_221 = QHBoxLayout(self.frame_61)
        self.horizontalLayout_221.setObjectName(u"horizontalLayout_221")
        self.pauseScan5 = QPushButton(self.frame_61)
        self.pauseScan5.setObjectName(u"pauseScan5")
        self.pauseScan5.setIcon(icon9)
        self.pauseScan5.setIconSize(QSize(24, 24))

        self.horizontalLayout_221.addWidget(self.pauseScan5)


        self.verticalLayout_60.addWidget(self.frame_61)


        self.verticalLayout_56.addWidget(self.widget_152)


        self.horizontalLayout_320.addWidget(self.widget_141)

        self.stackedWidget_6.addWidget(self.RamBoosterPage1)
        self.RamBoosterPage2 = QWidget()
        self.RamBoosterPage2.setObjectName(u"RamBoosterPage2")
        self.horizontalLayout_321 = QHBoxLayout(self.RamBoosterPage2)
        self.horizontalLayout_321.setObjectName(u"horizontalLayout_321")
        self.widget_221 = QWidget(self.RamBoosterPage2)
        self.widget_221.setObjectName(u"widget_221")
        self.verticalLayout_97 = QVBoxLayout(self.widget_221)
        self.verticalLayout_97.setSpacing(0)
        self.verticalLayout_97.setObjectName(u"verticalLayout_97")
        self.verticalLayout_97.setContentsMargins(0, 0, 0, 200)
        self.widget_222 = QWidget(self.widget_221)
        self.widget_222.setObjectName(u"widget_222")
        self.widget_222.setMinimumSize(QSize(0, 50))
        self.widget_222.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_331 = QHBoxLayout(self.widget_222)
        self.horizontalLayout_331.setSpacing(0)
        self.horizontalLayout_331.setObjectName(u"horizontalLayout_331")
        self.horizontalLayout_331.setContentsMargins(0, 0, 0, 0)
        self.back5 = QPushButton(self.widget_222)
        self.back5.setObjectName(u"back5")
        self.back5.setStyleSheet(u"border-radius:22px;\n"
"padding:10px;")
        icon17 = QIcon()
        icon17.addFile(u":/feather/resources/feather/arrow-left.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.back5.setIcon(icon17)
        self.back5.setIconSize(QSize(24, 24))

        self.horizontalLayout_331.addWidget(self.back5, 0, Qt.AlignLeft)


        self.verticalLayout_97.addWidget(self.widget_222)

        self.widget_223 = QWidget(self.widget_221)
        self.widget_223.setObjectName(u"widget_223")
        sizePolicy.setHeightForWidth(self.widget_223.sizePolicy().hasHeightForWidth())
        self.widget_223.setSizePolicy(sizePolicy)
        self.verticalLayout_98 = QVBoxLayout(self.widget_223)
        self.verticalLayout_98.setSpacing(50)
        self.verticalLayout_98.setObjectName(u"verticalLayout_98")
        self.verticalLayout_98.setContentsMargins(0, 0, 0, 0)
        self.widget_224 = QWidget(self.widget_223)
        self.widget_224.setObjectName(u"widget_224")
        self.widget_224.setMinimumSize(QSize(0, 200))
        self.widget_224.setMaximumSize(QSize(16777215, 200))
        self.verticalLayout_99 = QVBoxLayout(self.widget_224)
        self.verticalLayout_99.setSpacing(0)
        self.verticalLayout_99.setObjectName(u"verticalLayout_99")
        self.verticalLayout_99.setContentsMargins(0, 0, 0, 0)
        self.widget_226 = QWidget(self.widget_224)
        self.widget_226.setObjectName(u"widget_226")
        self.horizontalLayout_322 = QHBoxLayout(self.widget_226)
        self.horizontalLayout_322.setSpacing(0)
        self.horizontalLayout_322.setObjectName(u"horizontalLayout_322")
        self.horizontalLayout_322.setContentsMargins(0, 0, 0, 0)
        self.frame_105 = QFrame(self.widget_226)
        self.frame_105.setObjectName(u"frame_105")
        self.frame_105.setFrameShape(QFrame.StyledPanel)
        self.frame_105.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_323 = QHBoxLayout(self.frame_105)
        self.horizontalLayout_323.setSpacing(0)
        self.horizontalLayout_323.setObjectName(u"horizontalLayout_323")
        self.horizontalLayout_323.setContentsMargins(0, 0, 0, 0)
        self.label_73 = QLabel(self.frame_105)
        self.label_73.setObjectName(u"label_73")
        self.label_73.setMinimumSize(QSize(100, 100))
        self.label_73.setMaximumSize(QSize(100, 100))
        self.label_73.setPixmap(QPixmap(u":/images/resources/images/boost.png"))
        self.label_73.setScaledContents(True)

        self.horizontalLayout_323.addWidget(self.label_73)


        self.horizontalLayout_322.addWidget(self.frame_105)


        self.verticalLayout_99.addWidget(self.widget_226)

        self.widget_227 = QWidget(self.widget_224)
        self.widget_227.setObjectName(u"widget_227")
        self.widget_227.setMinimumSize(QSize(0, 75))
        self.widget_227.setMaximumSize(QSize(16777215, 75))
        self.verticalLayout_100 = QVBoxLayout(self.widget_227)
        self.verticalLayout_100.setSpacing(0)
        self.verticalLayout_100.setObjectName(u"verticalLayout_100")
        self.verticalLayout_100.setContentsMargins(0, 0, 0, 0)
        self.widget_228 = QWidget(self.widget_227)
        self.widget_228.setObjectName(u"widget_228")
        self.horizontalLayout_324 = QHBoxLayout(self.widget_228)
        self.horizontalLayout_324.setSpacing(0)
        self.horizontalLayout_324.setObjectName(u"horizontalLayout_324")
        self.horizontalLayout_324.setContentsMargins(0, 0, 0, 0)
        self.frame_106 = QFrame(self.widget_228)
        self.frame_106.setObjectName(u"frame_106")
        self.frame_106.setFrameShape(QFrame.StyledPanel)
        self.frame_106.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_326 = QHBoxLayout(self.frame_106)
        self.horizontalLayout_326.setSpacing(0)
        self.horizontalLayout_326.setObjectName(u"horizontalLayout_326")
        self.horizontalLayout_326.setContentsMargins(0, 0, 0, 0)
        self.SuccessLabel5 = QLabel(self.frame_106)
        self.SuccessLabel5.setObjectName(u"SuccessLabel5")
        self.SuccessLabel5.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_326.addWidget(self.SuccessLabel5)


        self.horizontalLayout_324.addWidget(self.frame_106)


        self.verticalLayout_100.addWidget(self.widget_228)

        self.widget_229 = QWidget(self.widget_227)
        self.widget_229.setObjectName(u"widget_229")
        self.horizontalLayout_325 = QHBoxLayout(self.widget_229)
        self.horizontalLayout_325.setSpacing(0)
        self.horizontalLayout_325.setObjectName(u"horizontalLayout_325")
        self.horizontalLayout_325.setContentsMargins(0, 0, 0, 0)
        self.frame_107 = QFrame(self.widget_229)
        self.frame_107.setObjectName(u"frame_107")
        self.frame_107.setFrameShape(QFrame.StyledPanel)
        self.frame_107.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_327 = QHBoxLayout(self.frame_107)
        self.horizontalLayout_327.setSpacing(0)
        self.horizontalLayout_327.setObjectName(u"horizontalLayout_327")
        self.horizontalLayout_327.setContentsMargins(0, 0, 0, 0)
        self.label_75 = QLabel(self.frame_107)
        self.label_75.setObjectName(u"label_75")
        self.label_75.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_327.addWidget(self.label_75)


        self.horizontalLayout_325.addWidget(self.frame_107)


        self.verticalLayout_100.addWidget(self.widget_229)


        self.verticalLayout_99.addWidget(self.widget_227)


        self.verticalLayout_98.addWidget(self.widget_224)

        self.widget_225 = QWidget(self.widget_223)
        self.widget_225.setObjectName(u"widget_225")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.MinimumExpanding)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.widget_225.sizePolicy().hasHeightForWidth())
        self.widget_225.setSizePolicy(sizePolicy5)
        self.horizontalLayout_328 = QHBoxLayout(self.widget_225)
        self.horizontalLayout_328.setSpacing(0)
        self.horizontalLayout_328.setObjectName(u"horizontalLayout_328")
        self.horizontalLayout_328.setContentsMargins(0, 0, 0, 0)
        self.widget_230 = QWidget(self.widget_225)
        self.widget_230.setObjectName(u"widget_230")
        self.verticalLayout_101 = QVBoxLayout(self.widget_230)
        self.verticalLayout_101.setSpacing(0)
        self.verticalLayout_101.setObjectName(u"verticalLayout_101")
        self.verticalLayout_101.setContentsMargins(0, 0, 0, 0)
        self.frame_108 = QFrame(self.widget_230)
        self.frame_108.setObjectName(u"frame_108")
        self.frame_108.setFrameShape(QFrame.StyledPanel)
        self.frame_108.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_329 = QHBoxLayout(self.frame_108)
        self.horizontalLayout_329.setObjectName(u"horizontalLayout_329")
        self.pushButton_16 = QPushButton(self.frame_108)
        self.pushButton_16.setObjectName(u"pushButton_16")
        self.pushButton_16.setIcon(icon15)
        self.pushButton_16.setIconSize(QSize(24, 24))

        self.horizontalLayout_329.addWidget(self.pushButton_16)


        self.verticalLayout_101.addWidget(self.frame_108)

        self.frame_109 = QFrame(self.widget_230)
        self.frame_109.setObjectName(u"frame_109")
        self.frame_109.setFrameShape(QFrame.StyledPanel)
        self.frame_109.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_330 = QHBoxLayout(self.frame_109)
        self.horizontalLayout_330.setObjectName(u"horizontalLayout_330")
        self.pushButton_17 = QPushButton(self.frame_109)
        self.pushButton_17.setObjectName(u"pushButton_17")
        self.pushButton_17.setIcon(icon15)
        self.pushButton_17.setIconSize(QSize(24, 24))

        self.horizontalLayout_330.addWidget(self.pushButton_17)


        self.verticalLayout_101.addWidget(self.frame_109)


        self.horizontalLayout_328.addWidget(self.widget_230)


        self.verticalLayout_98.addWidget(self.widget_225)


        self.verticalLayout_97.addWidget(self.widget_223)


        self.horizontalLayout_321.addWidget(self.widget_221)

        self.stackedWidget_6.addWidget(self.RamBoosterPage2)

        self.verticalLayout_55.addWidget(self.stackedWidget_6)


        self.horizontalLayout_210.addWidget(self.left5)


        self.horizontalLayout_209.addWidget(self.widget_140)

        self.widget_153 = QWidget(self.widget_139)
        self.widget_153.setObjectName(u"widget_153")
        self.horizontalLayout_222 = QHBoxLayout(self.widget_153)
        self.horizontalLayout_222.setObjectName(u"horizontalLayout_222")
        self.right5 = QWidget(self.widget_153)
        self.right5.setObjectName(u"right5")
        self.right5.setMinimumSize(QSize(453, 0))
        self.right5.setMaximumSize(QSize(453, 16777215))
        self.verticalLayout_61 = QVBoxLayout(self.right5)
        self.verticalLayout_61.setObjectName(u"verticalLayout_61")
        self.widget_154 = QWidget(self.right5)
        self.widget_154.setObjectName(u"widget_154")
        self.widget_154.setMinimumSize(QSize(0, 135))
        self.widget_154.setMaximumSize(QSize(16777215, 135))
        self.verticalLayout_62 = QVBoxLayout(self.widget_154)
        self.verticalLayout_62.setSpacing(11)
        self.verticalLayout_62.setObjectName(u"verticalLayout_62")
        self.verticalLayout_62.setContentsMargins(11, 11, 11, 11)
        self.widget_155 = QWidget(self.widget_154)
        self.widget_155.setObjectName(u"widget_155")
        self.horizontalLayout_223 = QHBoxLayout(self.widget_155)
        self.horizontalLayout_223.setSpacing(0)
        self.horizontalLayout_223.setObjectName(u"horizontalLayout_223")
        self.horizontalLayout_223.setContentsMargins(0, 0, 0, 0)
        self.frame_62 = QFrame(self.widget_155)
        self.frame_62.setObjectName(u"frame_62")
        self.frame_62.setFrameShape(QFrame.StyledPanel)
        self.frame_62.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_224 = QHBoxLayout(self.frame_62)
        self.horizontalLayout_224.setSpacing(0)
        self.horizontalLayout_224.setObjectName(u"horizontalLayout_224")
        self.horizontalLayout_224.setContentsMargins(0, 0, 0, 0)
        self.pageHeading5 = QLabel(self.frame_62)
        self.pageHeading5.setObjectName(u"pageHeading5")

        self.horizontalLayout_224.addWidget(self.pageHeading5)


        self.horizontalLayout_223.addWidget(self.frame_62)


        self.verticalLayout_62.addWidget(self.widget_155)

        self.widget_156 = QWidget(self.widget_154)
        self.widget_156.setObjectName(u"widget_156")
        self.horizontalLayout_225 = QHBoxLayout(self.widget_156)
        self.horizontalLayout_225.setSpacing(0)
        self.horizontalLayout_225.setObjectName(u"horizontalLayout_225")
        self.horizontalLayout_225.setContentsMargins(0, 0, 0, 0)
        self.frame_63 = QFrame(self.widget_156)
        self.frame_63.setObjectName(u"frame_63")
        self.frame_63.setFrameShape(QFrame.StyledPanel)
        self.frame_63.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_226 = QHBoxLayout(self.frame_63)
        self.horizontalLayout_226.setSpacing(0)
        self.horizontalLayout_226.setObjectName(u"horizontalLayout_226")
        self.horizontalLayout_226.setContentsMargins(0, 0, 0, 0)
        self.label_56 = QLabel(self.frame_63)
        self.label_56.setObjectName(u"label_56")
        self.label_56.setStyleSheet(u"")
        self.label_56.setWordWrap(True)

        self.horizontalLayout_226.addWidget(self.label_56)


        self.horizontalLayout_225.addWidget(self.frame_63)


        self.verticalLayout_62.addWidget(self.widget_156)


        self.verticalLayout_61.addWidget(self.widget_154)

        self.widget_158 = QWidget(self.right5)
        self.widget_158.setObjectName(u"widget_158")
        self.horizontalLayout_228 = QHBoxLayout(self.widget_158)
        self.horizontalLayout_228.setObjectName(u"horizontalLayout_228")
        self.widget_159 = QWidget(self.widget_158)
        self.widget_159.setObjectName(u"widget_159")
        self.horizontalLayout_229 = QHBoxLayout(self.widget_159)
        self.horizontalLayout_229.setSpacing(0)
        self.horizontalLayout_229.setObjectName(u"horizontalLayout_229")
        self.horizontalLayout_229.setContentsMargins(0, 0, 0, 0)
        self.label_57 = QLabel(self.widget_159)
        self.label_57.setObjectName(u"label_57")
        self.label_57.setWordWrap(True)

        self.horizontalLayout_229.addWidget(self.label_57, 0, Qt.AlignTop)


        self.horizontalLayout_228.addWidget(self.widget_159)


        self.verticalLayout_61.addWidget(self.widget_158)


        self.horizontalLayout_222.addWidget(self.right5)


        self.horizontalLayout_209.addWidget(self.widget_153)


        self.horizontalLayout_208.addWidget(self.widget_139, 0, Qt.AlignTop)


        self.horizontalLayout_207.addWidget(self.centerContent6)


        self.horizontalLayout_230.addWidget(self.RamBoosterSubContainer)

        self.scrollArea_6.setWidget(self.scrollAreaWidgetContents_6)

        self.horizontalLayout_206.addWidget(self.scrollArea_6)

        self.stackedWidget.addWidget(self.RamBoosterPage)
        self.RealTimeProtectionPage = QWidget()
        self.RealTimeProtectionPage.setObjectName(u"RealTimeProtectionPage")
        self.horizontalLayout_217 = QHBoxLayout(self.RealTimeProtectionPage)
        self.horizontalLayout_217.setSpacing(0)
        self.horizontalLayout_217.setObjectName(u"horizontalLayout_217")
        self.horizontalLayout_217.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_7 = QScrollArea(self.RealTimeProtectionPage)
        self.scrollArea_7.setObjectName(u"scrollArea_7")
        self.scrollArea_7.setWidgetResizable(True)
        self.scrollAreaWidgetContents_7 = QWidget()
        self.scrollAreaWidgetContents_7.setObjectName(u"scrollAreaWidgetContents_7")
        self.scrollAreaWidgetContents_7.setGeometry(QRect(0, 0, 950, 1000))
        self.horizontalLayout_220 = QHBoxLayout(self.scrollAreaWidgetContents_7)
        self.horizontalLayout_220.setSpacing(0)
        self.horizontalLayout_220.setObjectName(u"horizontalLayout_220")
        self.horizontalLayout_220.setContentsMargins(0, 0, 0, 0)
        self.RealTimeProtectionSubContainer = QWidget(self.scrollAreaWidgetContents_7)
        self.RealTimeProtectionSubContainer.setObjectName(u"RealTimeProtectionSubContainer")
        self.RealTimeProtectionSubContainer.setMinimumSize(QSize(0, 1000))
        self.horizontalLayout_227 = QHBoxLayout(self.RealTimeProtectionSubContainer)
        self.horizontalLayout_227.setSpacing(0)
        self.horizontalLayout_227.setObjectName(u"horizontalLayout_227")
        self.horizontalLayout_227.setContentsMargins(0, 0, 0, 0)
        self.centerContent7 = QWidget(self.RealTimeProtectionSubContainer)
        self.centerContent7.setObjectName(u"centerContent7")
        self.centerContent7.setMinimumSize(QSize(950, 0))
        self.centerContent7.setMaximumSize(QSize(950, 16777215))
        self.horizontalLayout_231 = QHBoxLayout(self.centerContent7)
        self.horizontalLayout_231.setSpacing(0)
        self.horizontalLayout_231.setObjectName(u"horizontalLayout_231")
        self.horizontalLayout_231.setContentsMargins(0, 50, 0, 0)
        self.centerCard1 = QWidget(self.centerContent7)
        self.centerCard1.setObjectName(u"centerCard1")
        self.centerCard1.setMinimumSize(QSize(453, 678))
        self.centerCard1.setMaximumSize(QSize(453, 678))
        self.verticalLayout_66 = QVBoxLayout(self.centerCard1)
        self.verticalLayout_66.setSpacing(0)
        self.verticalLayout_66.setObjectName(u"verticalLayout_66")
        self.verticalLayout_66.setContentsMargins(18, 11, 18, 18)
        self.widget_147 = QWidget(self.centerCard1)
        self.widget_147.setObjectName(u"widget_147")
        self.widget_147.setMinimumSize(QSize(0, 300))
        self.widget_147.setMaximumSize(QSize(16777215, 300))
        self.verticalLayout_63 = QVBoxLayout(self.widget_147)
        self.verticalLayout_63.setSpacing(0)
        self.verticalLayout_63.setObjectName(u"verticalLayout_63")
        self.verticalLayout_63.setContentsMargins(0, 0, 0, 0)
        self.widget_151 = QWidget(self.widget_147)
        self.widget_151.setObjectName(u"widget_151")
        self.verticalLayout_64 = QVBoxLayout(self.widget_151)
        self.verticalLayout_64.setSpacing(0)
        self.verticalLayout_64.setObjectName(u"verticalLayout_64")
        self.verticalLayout_64.setContentsMargins(0, 0, 0, 0)
        self.frame_65 = QFrame(self.widget_151)
        self.frame_65.setObjectName(u"frame_65")
        self.frame_65.setFrameShape(QFrame.StyledPanel)
        self.frame_65.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_233 = QHBoxLayout(self.frame_65)
        self.horizontalLayout_233.setSpacing(0)
        self.horizontalLayout_233.setObjectName(u"horizontalLayout_233")
        self.horizontalLayout_233.setContentsMargins(0, 0, 0, 0)
        self.pageHeading6 = QLabel(self.frame_65)
        self.pageHeading6.setObjectName(u"pageHeading6")

        self.horizontalLayout_233.addWidget(self.pageHeading6)


        self.verticalLayout_64.addWidget(self.frame_65)

        self.frame_64 = QFrame(self.widget_151)
        self.frame_64.setObjectName(u"frame_64")
        self.frame_64.setFrameShape(QFrame.StyledPanel)
        self.frame_64.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_234 = QHBoxLayout(self.frame_64)
        self.horizontalLayout_234.setSpacing(0)
        self.horizontalLayout_234.setObjectName(u"horizontalLayout_234")
        self.horizontalLayout_234.setContentsMargins(0, 0, 0, 0)
        self.label_58 = QLabel(self.frame_64)
        self.label_58.setObjectName(u"label_58")
        self.label_58.setStyleSheet(u"")
        self.label_58.setWordWrap(True)

        self.horizontalLayout_234.addWidget(self.label_58)


        self.verticalLayout_64.addWidget(self.frame_64)


        self.verticalLayout_63.addWidget(self.widget_151)

        self.widget_157 = QWidget(self.widget_147)
        self.widget_157.setObjectName(u"widget_157")
        self.verticalLayout_65 = QVBoxLayout(self.widget_157)
        self.verticalLayout_65.setSpacing(0)
        self.verticalLayout_65.setObjectName(u"verticalLayout_65")
        self.verticalLayout_65.setContentsMargins(0, 0, 0, 0)
        self.widget_160 = QWidget(self.widget_157)
        self.widget_160.setObjectName(u"widget_160")
        self.widget_160.setContextMenuPolicy(Qt.PreventContextMenu)
        self.horizontalLayout_235 = QHBoxLayout(self.widget_160)
        self.horizontalLayout_235.setSpacing(0)
        self.horizontalLayout_235.setObjectName(u"horizontalLayout_235")
        self.horizontalLayout_235.setContentsMargins(10, 0, 10, 0)
        self.frame_66 = QFrame(self.widget_160)
        self.frame_66.setObjectName(u"frame_66")
        self.frame_66.setFrameShape(QFrame.StyledPanel)
        self.frame_66.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_237 = QHBoxLayout(self.frame_66)
        self.horizontalLayout_237.setSpacing(0)
        self.horizontalLayout_237.setObjectName(u"horizontalLayout_237")
        self.horizontalLayout_237.setContentsMargins(0, 0, 0, 0)
        self.label_52 = QLabel(self.frame_66)
        self.label_52.setObjectName(u"label_52")

        self.horizontalLayout_237.addWidget(self.label_52)


        self.horizontalLayout_235.addWidget(self.frame_66)

        self.frame_67 = QFrame(self.widget_160)
        self.frame_67.setObjectName(u"frame_67")
        self.frame_67.setFrameShape(QFrame.StyledPanel)
        self.frame_67.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_239 = QHBoxLayout(self.frame_67)
        self.horizontalLayout_239.setSpacing(0)
        self.horizontalLayout_239.setObjectName(u"horizontalLayout_239")
        self.horizontalLayout_239.setContentsMargins(0, 0, 0, 0)
        self.realTimeBtn = QPushButton(self.frame_67)
        self.realTimeBtn.setObjectName(u"realTimeBtn")
        self.realTimeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_239.addWidget(self.realTimeBtn)


        self.horizontalLayout_235.addWidget(self.frame_67)


        self.verticalLayout_65.addWidget(self.widget_160)

        self.widget_161 = QWidget(self.widget_157)
        self.widget_161.setObjectName(u"widget_161")
        self.horizontalLayout_236 = QHBoxLayout(self.widget_161)
        self.horizontalLayout_236.setSpacing(0)
        self.horizontalLayout_236.setObjectName(u"horizontalLayout_236")
        self.horizontalLayout_236.setContentsMargins(0, 0, 0, 0)
        self.frame_68 = QFrame(self.widget_161)
        self.frame_68.setObjectName(u"frame_68")
        self.frame_68.setFrameShape(QFrame.StyledPanel)
        self.frame_68.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_238 = QHBoxLayout(self.frame_68)
        self.horizontalLayout_238.setSpacing(0)
        self.horizontalLayout_238.setObjectName(u"horizontalLayout_238")
        self.horizontalLayout_238.setContentsMargins(0, 0, 0, 0)
        self.label_55 = QLabel(self.frame_68)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_238.addWidget(self.label_55)


        self.horizontalLayout_236.addWidget(self.frame_68)


        self.verticalLayout_65.addWidget(self.widget_161)


        self.verticalLayout_63.addWidget(self.widget_157)


        self.verticalLayout_66.addWidget(self.widget_147, 0, Qt.AlignTop)

        self.widget_162 = QWidget(self.centerCard1)
        self.widget_162.setObjectName(u"widget_162")
        self.verticalLayout_67 = QVBoxLayout(self.widget_162)
        self.verticalLayout_67.setObjectName(u"verticalLayout_67")
        self.verticalLayout_67.setContentsMargins(0, 0, 0, 0)
        self.frame_69 = QFrame(self.widget_162)
        self.frame_69.setObjectName(u"frame_69")
        self.frame_69.setFrameShape(QFrame.StyledPanel)
        self.frame_69.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_232 = QHBoxLayout(self.frame_69)
        self.horizontalLayout_232.setSpacing(0)
        self.horizontalLayout_232.setObjectName(u"horizontalLayout_232")
        self.horizontalLayout_232.setContentsMargins(0, 0, 0, 0)
        self.warning4 = QLabel(self.frame_69)
        self.warning4.setObjectName(u"warning4")
        self.warning4.setWordWrap(True)

        self.horizontalLayout_232.addWidget(self.warning4)


        self.verticalLayout_67.addWidget(self.frame_69, 0, Qt.AlignTop)


        self.verticalLayout_66.addWidget(self.widget_162)


        self.horizontalLayout_231.addWidget(self.centerCard1, 0, Qt.AlignTop)


        self.horizontalLayout_227.addWidget(self.centerContent7)


        self.horizontalLayout_220.addWidget(self.RealTimeProtectionSubContainer)

        self.scrollArea_7.setWidget(self.scrollAreaWidgetContents_7)

        self.horizontalLayout_217.addWidget(self.scrollArea_7)

        self.stackedWidget.addWidget(self.RealTimeProtectionPage)
        self.alertsNNotification = QWidget()
        self.alertsNNotification.setObjectName(u"alertsNNotification")
        self.horizontalLayout_240 = QHBoxLayout(self.alertsNNotification)
        self.horizontalLayout_240.setSpacing(0)
        self.horizontalLayout_240.setObjectName(u"horizontalLayout_240")
        self.horizontalLayout_240.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_8 = QScrollArea(self.alertsNNotification)
        self.scrollArea_8.setObjectName(u"scrollArea_8")
        self.scrollArea_8.setWidgetResizable(True)
        self.scrollAreaWidgetContents_8 = QWidget()
        self.scrollAreaWidgetContents_8.setObjectName(u"scrollAreaWidgetContents_8")
        self.scrollAreaWidgetContents_8.setGeometry(QRect(0, 0, 1132, 850))
        self.horizontalLayout_251 = QHBoxLayout(self.scrollAreaWidgetContents_8)
        self.horizontalLayout_251.setSpacing(0)
        self.horizontalLayout_251.setObjectName(u"horizontalLayout_251")
        self.horizontalLayout_251.setContentsMargins(0, 0, 0, 0)
        self.alertsNNotificationSubContainer = QWidget(self.scrollAreaWidgetContents_8)
        self.alertsNNotificationSubContainer.setObjectName(u"alertsNNotificationSubContainer")
        self.alertsNNotificationSubContainer.setMinimumSize(QSize(0, 0))
        self.horizontalLayout_241 = QHBoxLayout(self.alertsNNotificationSubContainer)
        self.horizontalLayout_241.setSpacing(0)
        self.horizontalLayout_241.setObjectName(u"horizontalLayout_241")
        self.horizontalLayout_241.setContentsMargins(0, 0, 0, 0)
        self.centerContent8 = QWidget(self.alertsNNotificationSubContainer)
        self.centerContent8.setObjectName(u"centerContent8")
        self.centerContent8.setMinimumSize(QSize(950, 850))
        self.centerContent8.setMaximumSize(QSize(950, 850))
        self.horizontalLayout_242 = QHBoxLayout(self.centerContent8)
        self.horizontalLayout_242.setSpacing(0)
        self.horizontalLayout_242.setObjectName(u"horizontalLayout_242")
        self.horizontalLayout_242.setContentsMargins(0, 50, 0, 0)
        self.widget_163 = QWidget(self.centerContent8)
        self.widget_163.setObjectName(u"widget_163")
        self.verticalLayout_68 = QVBoxLayout(self.widget_163)
        self.verticalLayout_68.setSpacing(0)
        self.verticalLayout_68.setObjectName(u"verticalLayout_68")
        self.verticalLayout_68.setContentsMargins(0, 0, 0, 0)
        self.widget_164 = QWidget(self.widget_163)
        self.widget_164.setObjectName(u"widget_164")
        self.widget_164.setMinimumSize(QSize(0, 50))
        self.widget_164.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_243 = QHBoxLayout(self.widget_164)
        self.horizontalLayout_243.setSpacing(0)
        self.horizontalLayout_243.setObjectName(u"horizontalLayout_243")
        self.horizontalLayout_243.setContentsMargins(0, 0, 0, 0)
        self.frame_70 = QFrame(self.widget_164)
        self.frame_70.setObjectName(u"frame_70")
        self.frame_70.setFrameShape(QFrame.StyledPanel)
        self.frame_70.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_244 = QHBoxLayout(self.frame_70)
        self.horizontalLayout_244.setSpacing(0)
        self.horizontalLayout_244.setObjectName(u"horizontalLayout_244")
        self.horizontalLayout_244.setContentsMargins(0, 0, 0, 0)
        self.pageHeading7 = QLabel(self.frame_70)
        self.pageHeading7.setObjectName(u"pageHeading7")

        self.horizontalLayout_244.addWidget(self.pageHeading7)


        self.horizontalLayout_243.addWidget(self.frame_70)


        self.verticalLayout_68.addWidget(self.widget_164)

        self.widget_165 = QWidget(self.widget_163)
        self.widget_165.setObjectName(u"widget_165")
        sizePolicy.setHeightForWidth(self.widget_165.sizePolicy().hasHeightForWidth())
        self.widget_165.setSizePolicy(sizePolicy)
        self.horizontalLayout_245 = QHBoxLayout(self.widget_165)
        self.horizontalLayout_245.setSpacing(0)
        self.horizontalLayout_245.setObjectName(u"horizontalLayout_245")
        self.horizontalLayout_245.setContentsMargins(0, 0, 0, 0)
        self.alertsAndNotificationWhite = QWidget(self.widget_165)
        self.alertsAndNotificationWhite.setObjectName(u"alertsAndNotificationWhite")
        self.verticalLayout_102 = QVBoxLayout(self.alertsAndNotificationWhite)
        self.verticalLayout_102.setSpacing(0)
        self.verticalLayout_102.setObjectName(u"verticalLayout_102")
        self.verticalLayout_102.setContentsMargins(0, 0, 0, 0)
        self.widget_231 = QWidget(self.alertsAndNotificationWhite)
        self.widget_231.setObjectName(u"widget_231")
        self.widget_231.setMinimumSize(QSize(0, 50))
        self.widget_231.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_332 = QHBoxLayout(self.widget_231)
        self.horizontalLayout_332.setSpacing(5)
        self.horizontalLayout_332.setObjectName(u"horizontalLayout_332")
        self.horizontalLayout_332.setContentsMargins(0, 0, 0, 0)
        self.widget_233 = QWidget(self.widget_231)
        self.widget_233.setObjectName(u"widget_233")
        self.horizontalLayout_333 = QHBoxLayout(self.widget_233)
        self.horizontalLayout_333.setSpacing(0)
        self.horizontalLayout_333.setObjectName(u"horizontalLayout_333")
        self.horizontalLayout_333.setContentsMargins(0, 0, 0, 0)
        self.frame_110 = QFrame(self.widget_233)
        self.frame_110.setObjectName(u"frame_110")
        self.frame_110.setFrameShape(QFrame.StyledPanel)
        self.frame_110.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_342 = QHBoxLayout(self.frame_110)
        self.horizontalLayout_342.setSpacing(0)
        self.horizontalLayout_342.setObjectName(u"horizontalLayout_342")
        self.horizontalLayout_342.setContentsMargins(0, 0, 0, 0)
        self.pushButton_18 = QPushButton(self.frame_110)
        self.pushButton_18.setObjectName(u"pushButton_18")

        self.horizontalLayout_342.addWidget(self.pushButton_18)


        self.horizontalLayout_333.addWidget(self.frame_110)


        self.horizontalLayout_332.addWidget(self.widget_233)

        self.widget_234 = QWidget(self.widget_231)
        self.widget_234.setObjectName(u"widget_234")
        self.horizontalLayout_334 = QHBoxLayout(self.widget_234)
        self.horizontalLayout_334.setSpacing(0)
        self.horizontalLayout_334.setObjectName(u"horizontalLayout_334")
        self.horizontalLayout_334.setContentsMargins(0, 0, 0, 0)
        self.frame_111 = QFrame(self.widget_234)
        self.frame_111.setObjectName(u"frame_111")
        self.frame_111.setFrameShape(QFrame.StyledPanel)
        self.frame_111.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_338 = QHBoxLayout(self.frame_111)
        self.horizontalLayout_338.setSpacing(0)
        self.horizontalLayout_338.setObjectName(u"horizontalLayout_338")
        self.horizontalLayout_338.setContentsMargins(0, 0, 0, 0)
        self.pushButton_19 = QPushButton(self.frame_111)
        self.pushButton_19.setObjectName(u"pushButton_19")

        self.horizontalLayout_338.addWidget(self.pushButton_19)


        self.horizontalLayout_334.addWidget(self.frame_111)


        self.horizontalLayout_332.addWidget(self.widget_234)

        self.widget_235 = QWidget(self.widget_231)
        self.widget_235.setObjectName(u"widget_235")
        self.horizontalLayout_335 = QHBoxLayout(self.widget_235)
        self.horizontalLayout_335.setSpacing(0)
        self.horizontalLayout_335.setObjectName(u"horizontalLayout_335")
        self.horizontalLayout_335.setContentsMargins(0, 0, 0, 0)
        self.frame_112 = QFrame(self.widget_235)
        self.frame_112.setObjectName(u"frame_112")
        self.frame_112.setFrameShape(QFrame.StyledPanel)
        self.frame_112.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_341 = QHBoxLayout(self.frame_112)
        self.horizontalLayout_341.setSpacing(0)
        self.horizontalLayout_341.setObjectName(u"horizontalLayout_341")
        self.horizontalLayout_341.setContentsMargins(0, 0, 0, 0)
        self.pushButton_20 = QPushButton(self.frame_112)
        self.pushButton_20.setObjectName(u"pushButton_20")

        self.horizontalLayout_341.addWidget(self.pushButton_20)


        self.horizontalLayout_335.addWidget(self.frame_112)


        self.horizontalLayout_332.addWidget(self.widget_235)

        self.widget_236 = QWidget(self.widget_231)
        self.widget_236.setObjectName(u"widget_236")
        self.horizontalLayout_336 = QHBoxLayout(self.widget_236)
        self.horizontalLayout_336.setSpacing(0)
        self.horizontalLayout_336.setObjectName(u"horizontalLayout_336")
        self.horizontalLayout_336.setContentsMargins(0, 0, 0, 0)
        self.frame_113 = QFrame(self.widget_236)
        self.frame_113.setObjectName(u"frame_113")
        self.frame_113.setFrameShape(QFrame.StyledPanel)
        self.frame_113.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_340 = QHBoxLayout(self.frame_113)
        self.horizontalLayout_340.setSpacing(0)
        self.horizontalLayout_340.setObjectName(u"horizontalLayout_340")
        self.horizontalLayout_340.setContentsMargins(0, 0, 0, 0)
        self.pushButton_21 = QPushButton(self.frame_113)
        self.pushButton_21.setObjectName(u"pushButton_21")

        self.horizontalLayout_340.addWidget(self.pushButton_21)


        self.horizontalLayout_336.addWidget(self.frame_113)


        self.horizontalLayout_332.addWidget(self.widget_236)

        self.widget_237 = QWidget(self.widget_231)
        self.widget_237.setObjectName(u"widget_237")
        self.horizontalLayout_337 = QHBoxLayout(self.widget_237)
        self.horizontalLayout_337.setSpacing(0)
        self.horizontalLayout_337.setObjectName(u"horizontalLayout_337")
        self.horizontalLayout_337.setContentsMargins(0, 0, 0, 0)
        self.frame_114 = QFrame(self.widget_237)
        self.frame_114.setObjectName(u"frame_114")
        self.frame_114.setFrameShape(QFrame.StyledPanel)
        self.frame_114.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_339 = QHBoxLayout(self.frame_114)
        self.horizontalLayout_339.setSpacing(0)
        self.horizontalLayout_339.setObjectName(u"horizontalLayout_339")
        self.horizontalLayout_339.setContentsMargins(0, 0, 0, 0)
        self.pushButton_22 = QPushButton(self.frame_114)
        self.pushButton_22.setObjectName(u"pushButton_22")

        self.horizontalLayout_339.addWidget(self.pushButton_22)


        self.horizontalLayout_337.addWidget(self.frame_114)


        self.horizontalLayout_332.addWidget(self.widget_237)


        self.verticalLayout_102.addWidget(self.widget_231)

        self.widget_232 = QWidget(self.alertsAndNotificationWhite)
        self.widget_232.setObjectName(u"widget_232")
        sizePolicy.setHeightForWidth(self.widget_232.sizePolicy().hasHeightForWidth())
        self.widget_232.setSizePolicy(sizePolicy)
        self.verticalLayout_103 = QVBoxLayout(self.widget_232)
        self.verticalLayout_103.setSpacing(0)
        self.verticalLayout_103.setObjectName(u"verticalLayout_103")
        self.verticalLayout_103.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget_7 = QStackedWidget(self.widget_232)
        self.stackedWidget_7.setObjectName(u"stackedWidget_7")
        self.AllThreatsPage = QWidget()
        self.AllThreatsPage.setObjectName(u"AllThreatsPage")
        self.verticalLayout_104 = QVBoxLayout(self.AllThreatsPage)
        self.verticalLayout_104.setObjectName(u"verticalLayout_104")
        self.verticalLayout_104.setContentsMargins(-1, 11, -1, -1)
        self.widget_252 = QWidget(self.AllThreatsPage)
        self.widget_252.setObjectName(u"widget_252")
        self.widget_252.setMinimumSize(QSize(0, 50))
        self.verticalLayout_107 = QVBoxLayout(self.widget_252)
        self.verticalLayout_107.setSpacing(0)
        self.verticalLayout_107.setObjectName(u"verticalLayout_107")
        self.verticalLayout_107.setContentsMargins(0, 0, 0, 0)
        self.widget_238 = QWidget(self.widget_252)
        self.widget_238.setObjectName(u"widget_238")
        self.widget_238.setMinimumSize(QSize(0, 50))
        self.widget_238.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_343 = QHBoxLayout(self.widget_238)
        self.horizontalLayout_343.setSpacing(0)
        self.horizontalLayout_343.setObjectName(u"horizontalLayout_343")
        self.horizontalLayout_343.setContentsMargins(0, 0, 0, 0)
        self.widget_240 = QWidget(self.widget_238)
        self.widget_240.setObjectName(u"widget_240")
        self.widget_240.setMinimumSize(QSize(200, 0))
        self.widget_240.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_344 = QHBoxLayout(self.widget_240)
        self.horizontalLayout_344.setSpacing(0)
        self.horizontalLayout_344.setObjectName(u"horizontalLayout_344")
        self.horizontalLayout_344.setContentsMargins(0, 0, 0, 0)
        self.frame_115 = QFrame(self.widget_240)
        self.frame_115.setObjectName(u"frame_115")
        self.frame_115.setFrameShape(QFrame.StyledPanel)
        self.frame_115.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_347 = QHBoxLayout(self.frame_115)
        self.horizontalLayout_347.setSpacing(0)
        self.horizontalLayout_347.setObjectName(u"horizontalLayout_347")
        self.horizontalLayout_347.setContentsMargins(0, 0, 0, 0)
        self.pushButton_23 = QPushButton(self.frame_115)
        self.pushButton_23.setObjectName(u"pushButton_23")
        icon18 = QIcon()
        icon18.addFile(u":/feather/resources/feather/plus-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_23.setIcon(icon18)
        self.pushButton_23.setIconSize(QSize(24, 24))

        self.horizontalLayout_347.addWidget(self.pushButton_23)


        self.horizontalLayout_344.addWidget(self.frame_115)


        self.horizontalLayout_343.addWidget(self.widget_240, 0, Qt.AlignLeft)

        self.widget_241 = QWidget(self.widget_238)
        self.widget_241.setObjectName(u"widget_241")
        self.widget_241.setMinimumSize(QSize(235, 0))
        self.widget_241.setMaximumSize(QSize(235, 16777215))
        self.horizontalLayout_345 = QHBoxLayout(self.widget_241)
        self.horizontalLayout_345.setSpacing(0)
        self.horizontalLayout_345.setObjectName(u"horizontalLayout_345")
        self.horizontalLayout_345.setContentsMargins(0, 0, 0, 0)
        self.frame_116 = QFrame(self.widget_241)
        self.frame_116.setObjectName(u"frame_116")
        self.frame_116.setFrameShape(QFrame.StyledPanel)
        self.frame_116.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_346 = QHBoxLayout(self.frame_116)
        self.horizontalLayout_346.setSpacing(0)
        self.horizontalLayout_346.setObjectName(u"horizontalLayout_346")
        self.horizontalLayout_346.setContentsMargins(0, 0, 0, 0)
        self.pushButton_24 = QPushButton(self.frame_116)
        self.pushButton_24.setObjectName(u"pushButton_24")
        icon19 = QIcon()
        icon19.addFile(u":/feather/resources/feather/divide-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_24.setIcon(icon19)
        self.pushButton_24.setIconSize(QSize(24, 24))

        self.horizontalLayout_346.addWidget(self.pushButton_24)


        self.horizontalLayout_345.addWidget(self.frame_116)


        self.horizontalLayout_343.addWidget(self.widget_241, 0, Qt.AlignRight)


        self.verticalLayout_107.addWidget(self.widget_238)

        self.widget_239 = QWidget(self.widget_252)
        self.widget_239.setObjectName(u"widget_239")
        sizePolicy.setHeightForWidth(self.widget_239.sizePolicy().hasHeightForWidth())
        self.widget_239.setSizePolicy(sizePolicy)
        self.verticalLayout_105 = QVBoxLayout(self.widget_239)
        self.verticalLayout_105.setSpacing(0)
        self.verticalLayout_105.setObjectName(u"verticalLayout_105")
        self.verticalLayout_105.setContentsMargins(0, 0, 0, 0)
        self.widget_242 = QWidget(self.widget_239)
        self.widget_242.setObjectName(u"widget_242")
        self.widget_242.setMinimumSize(QSize(0, 40))
        self.widget_242.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_348 = QHBoxLayout(self.widget_242)
        self.horizontalLayout_348.setSpacing(0)
        self.horizontalLayout_348.setObjectName(u"horizontalLayout_348")
        self.horizontalLayout_348.setContentsMargins(0, 0, 0, 0)
        self.widget_244 = QWidget(self.widget_242)
        self.widget_244.setObjectName(u"widget_244")
        self.widget_244.setMinimumSize(QSize(100, 0))
        self.widget_244.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_349 = QHBoxLayout(self.widget_244)
        self.horizontalLayout_349.setSpacing(0)
        self.horizontalLayout_349.setObjectName(u"horizontalLayout_349")
        self.horizontalLayout_349.setContentsMargins(0, 0, 0, 0)
        self.frame_117 = QFrame(self.widget_244)
        self.frame_117.setObjectName(u"frame_117")
        self.frame_117.setFrameShape(QFrame.StyledPanel)
        self.frame_117.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_353 = QHBoxLayout(self.frame_117)
        self.horizontalLayout_353.setSpacing(0)
        self.horizontalLayout_353.setObjectName(u"horizontalLayout_353")
        self.horizontalLayout_353.setContentsMargins(0, 0, 0, 0)
        self.label_74 = QLabel(self.frame_117)
        self.label_74.setObjectName(u"label_74")
        self.label_74.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_353.addWidget(self.label_74)


        self.horizontalLayout_349.addWidget(self.frame_117)


        self.horizontalLayout_348.addWidget(self.widget_244)

        self.widget_245 = QWidget(self.widget_242)
        self.widget_245.setObjectName(u"widget_245")
        sizePolicy2.setHeightForWidth(self.widget_245.sizePolicy().hasHeightForWidth())
        self.widget_245.setSizePolicy(sizePolicy2)
        self.horizontalLayout_350 = QHBoxLayout(self.widget_245)
        self.horizontalLayout_350.setSpacing(0)
        self.horizontalLayout_350.setObjectName(u"horizontalLayout_350")
        self.horizontalLayout_350.setContentsMargins(0, 0, 0, 0)
        self.frame_118 = QFrame(self.widget_245)
        self.frame_118.setObjectName(u"frame_118")
        self.frame_118.setFrameShape(QFrame.StyledPanel)
        self.frame_118.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_354 = QHBoxLayout(self.frame_118)
        self.horizontalLayout_354.setSpacing(0)
        self.horizontalLayout_354.setObjectName(u"horizontalLayout_354")
        self.horizontalLayout_354.setContentsMargins(0, 0, 0, 0)
        self.label_76 = QLabel(self.frame_118)
        self.label_76.setObjectName(u"label_76")
        self.label_76.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_354.addWidget(self.label_76)


        self.horizontalLayout_350.addWidget(self.frame_118)


        self.horizontalLayout_348.addWidget(self.widget_245)

        self.widget_246 = QWidget(self.widget_242)
        self.widget_246.setObjectName(u"widget_246")
        sizePolicy2.setHeightForWidth(self.widget_246.sizePolicy().hasHeightForWidth())
        self.widget_246.setSizePolicy(sizePolicy2)
        self.horizontalLayout_351 = QHBoxLayout(self.widget_246)
        self.horizontalLayout_351.setSpacing(0)
        self.horizontalLayout_351.setObjectName(u"horizontalLayout_351")
        self.horizontalLayout_351.setContentsMargins(0, 0, 0, 0)
        self.frame_119 = QFrame(self.widget_246)
        self.frame_119.setObjectName(u"frame_119")
        self.frame_119.setFrameShape(QFrame.StyledPanel)
        self.frame_119.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_355 = QHBoxLayout(self.frame_119)
        self.horizontalLayout_355.setSpacing(0)
        self.horizontalLayout_355.setObjectName(u"horizontalLayout_355")
        self.horizontalLayout_355.setContentsMargins(0, 0, 0, 0)
        self.label_77 = QLabel(self.frame_119)
        self.label_77.setObjectName(u"label_77")
        self.label_77.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_355.addWidget(self.label_77)


        self.horizontalLayout_351.addWidget(self.frame_119)


        self.horizontalLayout_348.addWidget(self.widget_246)

        self.widget_247 = QWidget(self.widget_242)
        self.widget_247.setObjectName(u"widget_247")
        self.widget_247.setMinimumSize(QSize(120, 0))
        self.widget_247.setMaximumSize(QSize(120, 16777215))
        self.horizontalLayout_352 = QHBoxLayout(self.widget_247)
        self.horizontalLayout_352.setSpacing(0)
        self.horizontalLayout_352.setObjectName(u"horizontalLayout_352")
        self.horizontalLayout_352.setContentsMargins(0, 0, 0, 0)
        self.frame_120 = QFrame(self.widget_247)
        self.frame_120.setObjectName(u"frame_120")
        self.frame_120.setFrameShape(QFrame.StyledPanel)
        self.frame_120.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_356 = QHBoxLayout(self.frame_120)
        self.horizontalLayout_356.setSpacing(0)
        self.horizontalLayout_356.setObjectName(u"horizontalLayout_356")
        self.horizontalLayout_356.setContentsMargins(0, 0, 0, 0)
        self.label_78 = QLabel(self.frame_120)
        self.label_78.setObjectName(u"label_78")
        self.label_78.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_356.addWidget(self.label_78)


        self.horizontalLayout_352.addWidget(self.frame_120)


        self.horizontalLayout_348.addWidget(self.widget_247)


        self.verticalLayout_105.addWidget(self.widget_242)

        self.widget_243 = QWidget(self.widget_239)
        self.widget_243.setObjectName(u"widget_243")
        sizePolicy.setHeightForWidth(self.widget_243.sizePolicy().hasHeightForWidth())
        self.widget_243.setSizePolicy(sizePolicy)
        self.horizontalLayout_357 = QHBoxLayout(self.widget_243)
        self.horizontalLayout_357.setSpacing(0)
        self.horizontalLayout_357.setObjectName(u"horizontalLayout_357")
        self.horizontalLayout_357.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_9 = QScrollArea(self.widget_243)
        self.scrollArea_9.setObjectName(u"scrollArea_9")
        self.scrollArea_9.setWidgetResizable(True)
        self.scrollAreaWidgetContents_9 = QWidget()
        self.scrollAreaWidgetContents_9.setObjectName(u"scrollAreaWidgetContents_9")
        self.scrollAreaWidgetContents_9.setGeometry(QRect(0, 0, 928, 588))
        self.horizontalLayout_358 = QHBoxLayout(self.scrollAreaWidgetContents_9)
        self.horizontalLayout_358.setObjectName(u"horizontalLayout_358")
        self.widget_248 = QWidget(self.scrollAreaWidgetContents_9)
        self.widget_248.setObjectName(u"widget_248")
        self.horizontalLayout_359 = QHBoxLayout(self.widget_248)
        self.horizontalLayout_359.setSpacing(0)
        self.horizontalLayout_359.setObjectName(u"horizontalLayout_359")
        self.horizontalLayout_359.setContentsMargins(0, 0, 0, 0)
        self.widget_249 = QWidget(self.widget_248)
        self.widget_249.setObjectName(u"widget_249")
        self.widget_249.setMaximumSize(QSize(400, 200))
        self.verticalLayout_106 = QVBoxLayout(self.widget_249)
        self.verticalLayout_106.setSpacing(0)
        self.verticalLayout_106.setObjectName(u"verticalLayout_106")
        self.verticalLayout_106.setContentsMargins(0, 0, 0, 0)
        self.widget_250 = QWidget(self.widget_249)
        self.widget_250.setObjectName(u"widget_250")
        self.horizontalLayout_360 = QHBoxLayout(self.widget_250)
        self.horizontalLayout_360.setSpacing(0)
        self.horizontalLayout_360.setObjectName(u"horizontalLayout_360")
        self.horizontalLayout_360.setContentsMargins(0, 0, 0, 0)
        self.frame_121 = QFrame(self.widget_250)
        self.frame_121.setObjectName(u"frame_121")
        self.frame_121.setFrameShape(QFrame.StyledPanel)
        self.frame_121.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_362 = QHBoxLayout(self.frame_121)
        self.horizontalLayout_362.setSpacing(0)
        self.horizontalLayout_362.setObjectName(u"horizontalLayout_362")
        self.horizontalLayout_362.setContentsMargins(0, 0, 0, 0)
        self.label_79 = QLabel(self.frame_121)
        self.label_79.setObjectName(u"label_79")
        self.label_79.setMinimumSize(QSize(150, 150))
        self.label_79.setMaximumSize(QSize(150, 150))
        self.label_79.setPixmap(QPixmap(u":/images/resources/images/NotAnyThreats.png"))
        self.label_79.setScaledContents(True)

        self.horizontalLayout_362.addWidget(self.label_79)


        self.horizontalLayout_360.addWidget(self.frame_121)


        self.verticalLayout_106.addWidget(self.widget_250)

        self.widget_251 = QWidget(self.widget_249)
        self.widget_251.setObjectName(u"widget_251")
        self.horizontalLayout_361 = QHBoxLayout(self.widget_251)
        self.horizontalLayout_361.setSpacing(0)
        self.horizontalLayout_361.setObjectName(u"horizontalLayout_361")
        self.horizontalLayout_361.setContentsMargins(0, 0, 0, 0)
        self.frame_122 = QFrame(self.widget_251)
        self.frame_122.setObjectName(u"frame_122")
        self.frame_122.setFrameShape(QFrame.StyledPanel)
        self.frame_122.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_363 = QHBoxLayout(self.frame_122)
        self.horizontalLayout_363.setSpacing(0)
        self.horizontalLayout_363.setObjectName(u"horizontalLayout_363")
        self.horizontalLayout_363.setContentsMargins(0, 0, 0, 0)
        self.label_80 = QLabel(self.frame_122)
        self.label_80.setObjectName(u"label_80")
        self.label_80.setStyleSheet(u"color:  rgb(126, 34, 206);\n"
"font-weight : bold;\n"
"font-size: 16px;")
        self.label_80.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_363.addWidget(self.label_80)


        self.horizontalLayout_361.addWidget(self.frame_122)


        self.verticalLayout_106.addWidget(self.widget_251)


        self.horizontalLayout_359.addWidget(self.widget_249)


        self.horizontalLayout_358.addWidget(self.widget_248)

        self.scrollArea_9.setWidget(self.scrollAreaWidgetContents_9)

        self.horizontalLayout_357.addWidget(self.scrollArea_9)


        self.verticalLayout_105.addWidget(self.widget_243)


        self.verticalLayout_107.addWidget(self.widget_239)


        self.verticalLayout_104.addWidget(self.widget_252)

        self.stackedWidget_7.addWidget(self.AllThreatsPage)
        self.FullSystemScanThreatsPage = QWidget()
        self.FullSystemScanThreatsPage.setObjectName(u"FullSystemScanThreatsPage")
        self.horizontalLayout_385 = QHBoxLayout(self.FullSystemScanThreatsPage)
        self.horizontalLayout_385.setObjectName(u"horizontalLayout_385")
        self.widget_253 = QWidget(self.FullSystemScanThreatsPage)
        self.widget_253.setObjectName(u"widget_253")
        self.widget_253.setMinimumSize(QSize(0, 50))
        self.verticalLayout_108 = QVBoxLayout(self.widget_253)
        self.verticalLayout_108.setSpacing(0)
        self.verticalLayout_108.setObjectName(u"verticalLayout_108")
        self.verticalLayout_108.setContentsMargins(0, 0, 0, 0)
        self.widget_254 = QWidget(self.widget_253)
        self.widget_254.setObjectName(u"widget_254")
        self.widget_254.setMinimumSize(QSize(0, 50))
        self.widget_254.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_364 = QHBoxLayout(self.widget_254)
        self.horizontalLayout_364.setSpacing(0)
        self.horizontalLayout_364.setObjectName(u"horizontalLayout_364")
        self.horizontalLayout_364.setContentsMargins(0, 0, 0, 0)
        self.widget_255 = QWidget(self.widget_254)
        self.widget_255.setObjectName(u"widget_255")
        self.widget_255.setMinimumSize(QSize(200, 0))
        self.widget_255.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_365 = QHBoxLayout(self.widget_255)
        self.horizontalLayout_365.setSpacing(0)
        self.horizontalLayout_365.setObjectName(u"horizontalLayout_365")
        self.horizontalLayout_365.setContentsMargins(0, 0, 0, 0)
        self.frame_123 = QFrame(self.widget_255)
        self.frame_123.setObjectName(u"frame_123")
        self.frame_123.setFrameShape(QFrame.StyledPanel)
        self.frame_123.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_366 = QHBoxLayout(self.frame_123)
        self.horizontalLayout_366.setSpacing(0)
        self.horizontalLayout_366.setObjectName(u"horizontalLayout_366")
        self.horizontalLayout_366.setContentsMargins(0, 0, 0, 0)
        self.pushButton_25 = QPushButton(self.frame_123)
        self.pushButton_25.setObjectName(u"pushButton_25")
        self.pushButton_25.setIcon(icon18)
        self.pushButton_25.setIconSize(QSize(24, 24))

        self.horizontalLayout_366.addWidget(self.pushButton_25)


        self.horizontalLayout_365.addWidget(self.frame_123)


        self.horizontalLayout_364.addWidget(self.widget_255, 0, Qt.AlignLeft)

        self.widget_256 = QWidget(self.widget_254)
        self.widget_256.setObjectName(u"widget_256")
        self.widget_256.setMinimumSize(QSize(235, 0))
        self.widget_256.setMaximumSize(QSize(235, 16777215))
        self.horizontalLayout_367 = QHBoxLayout(self.widget_256)
        self.horizontalLayout_367.setSpacing(0)
        self.horizontalLayout_367.setObjectName(u"horizontalLayout_367")
        self.horizontalLayout_367.setContentsMargins(0, 0, 0, 0)
        self.frame_124 = QFrame(self.widget_256)
        self.frame_124.setObjectName(u"frame_124")
        self.frame_124.setFrameShape(QFrame.StyledPanel)
        self.frame_124.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_368 = QHBoxLayout(self.frame_124)
        self.horizontalLayout_368.setSpacing(0)
        self.horizontalLayout_368.setObjectName(u"horizontalLayout_368")
        self.horizontalLayout_368.setContentsMargins(0, 0, 0, 0)
        self.pushButton_26 = QPushButton(self.frame_124)
        self.pushButton_26.setObjectName(u"pushButton_26")
        self.pushButton_26.setIcon(icon19)
        self.pushButton_26.setIconSize(QSize(24, 24))

        self.horizontalLayout_368.addWidget(self.pushButton_26)


        self.horizontalLayout_367.addWidget(self.frame_124)


        self.horizontalLayout_364.addWidget(self.widget_256, 0, Qt.AlignRight)


        self.verticalLayout_108.addWidget(self.widget_254)

        self.widget_257 = QWidget(self.widget_253)
        self.widget_257.setObjectName(u"widget_257")
        sizePolicy.setHeightForWidth(self.widget_257.sizePolicy().hasHeightForWidth())
        self.widget_257.setSizePolicy(sizePolicy)
        self.verticalLayout_109 = QVBoxLayout(self.widget_257)
        self.verticalLayout_109.setSpacing(0)
        self.verticalLayout_109.setObjectName(u"verticalLayout_109")
        self.verticalLayout_109.setContentsMargins(0, 0, 0, 0)
        self.widget_258 = QWidget(self.widget_257)
        self.widget_258.setObjectName(u"widget_258")
        self.widget_258.setMinimumSize(QSize(0, 40))
        self.widget_258.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_369 = QHBoxLayout(self.widget_258)
        self.horizontalLayout_369.setSpacing(0)
        self.horizontalLayout_369.setObjectName(u"horizontalLayout_369")
        self.horizontalLayout_369.setContentsMargins(0, 0, 0, 0)
        self.widget_259 = QWidget(self.widget_258)
        self.widget_259.setObjectName(u"widget_259")
        self.widget_259.setMinimumSize(QSize(100, 0))
        self.widget_259.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_370 = QHBoxLayout(self.widget_259)
        self.horizontalLayout_370.setSpacing(0)
        self.horizontalLayout_370.setObjectName(u"horizontalLayout_370")
        self.horizontalLayout_370.setContentsMargins(0, 0, 0, 0)
        self.frame_125 = QFrame(self.widget_259)
        self.frame_125.setObjectName(u"frame_125")
        self.frame_125.setFrameShape(QFrame.StyledPanel)
        self.frame_125.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_371 = QHBoxLayout(self.frame_125)
        self.horizontalLayout_371.setSpacing(0)
        self.horizontalLayout_371.setObjectName(u"horizontalLayout_371")
        self.horizontalLayout_371.setContentsMargins(0, 0, 0, 0)
        self.label_81 = QLabel(self.frame_125)
        self.label_81.setObjectName(u"label_81")
        self.label_81.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_371.addWidget(self.label_81)


        self.horizontalLayout_370.addWidget(self.frame_125)


        self.horizontalLayout_369.addWidget(self.widget_259)

        self.widget_260 = QWidget(self.widget_258)
        self.widget_260.setObjectName(u"widget_260")
        sizePolicy2.setHeightForWidth(self.widget_260.sizePolicy().hasHeightForWidth())
        self.widget_260.setSizePolicy(sizePolicy2)
        self.horizontalLayout_372 = QHBoxLayout(self.widget_260)
        self.horizontalLayout_372.setSpacing(0)
        self.horizontalLayout_372.setObjectName(u"horizontalLayout_372")
        self.horizontalLayout_372.setContentsMargins(0, 0, 0, 0)
        self.frame_126 = QFrame(self.widget_260)
        self.frame_126.setObjectName(u"frame_126")
        self.frame_126.setFrameShape(QFrame.StyledPanel)
        self.frame_126.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_373 = QHBoxLayout(self.frame_126)
        self.horizontalLayout_373.setSpacing(0)
        self.horizontalLayout_373.setObjectName(u"horizontalLayout_373")
        self.horizontalLayout_373.setContentsMargins(0, 0, 0, 0)
        self.label_82 = QLabel(self.frame_126)
        self.label_82.setObjectName(u"label_82")
        self.label_82.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_373.addWidget(self.label_82)


        self.horizontalLayout_372.addWidget(self.frame_126)


        self.horizontalLayout_369.addWidget(self.widget_260)

        self.widget_261 = QWidget(self.widget_258)
        self.widget_261.setObjectName(u"widget_261")
        sizePolicy2.setHeightForWidth(self.widget_261.sizePolicy().hasHeightForWidth())
        self.widget_261.setSizePolicy(sizePolicy2)
        self.horizontalLayout_374 = QHBoxLayout(self.widget_261)
        self.horizontalLayout_374.setSpacing(0)
        self.horizontalLayout_374.setObjectName(u"horizontalLayout_374")
        self.horizontalLayout_374.setContentsMargins(0, 0, 0, 0)
        self.frame_127 = QFrame(self.widget_261)
        self.frame_127.setObjectName(u"frame_127")
        self.frame_127.setFrameShape(QFrame.StyledPanel)
        self.frame_127.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_375 = QHBoxLayout(self.frame_127)
        self.horizontalLayout_375.setSpacing(0)
        self.horizontalLayout_375.setObjectName(u"horizontalLayout_375")
        self.horizontalLayout_375.setContentsMargins(0, 0, 0, 0)
        self.label_83 = QLabel(self.frame_127)
        self.label_83.setObjectName(u"label_83")
        self.label_83.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_375.addWidget(self.label_83)


        self.horizontalLayout_374.addWidget(self.frame_127)


        self.horizontalLayout_369.addWidget(self.widget_261)

        self.widget_262 = QWidget(self.widget_258)
        self.widget_262.setObjectName(u"widget_262")
        self.widget_262.setMinimumSize(QSize(120, 0))
        self.widget_262.setMaximumSize(QSize(120, 16777215))
        self.horizontalLayout_376 = QHBoxLayout(self.widget_262)
        self.horizontalLayout_376.setSpacing(0)
        self.horizontalLayout_376.setObjectName(u"horizontalLayout_376")
        self.horizontalLayout_376.setContentsMargins(0, 0, 0, 0)
        self.frame_128 = QFrame(self.widget_262)
        self.frame_128.setObjectName(u"frame_128")
        self.frame_128.setFrameShape(QFrame.StyledPanel)
        self.frame_128.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_377 = QHBoxLayout(self.frame_128)
        self.horizontalLayout_377.setSpacing(0)
        self.horizontalLayout_377.setObjectName(u"horizontalLayout_377")
        self.horizontalLayout_377.setContentsMargins(0, 0, 0, 0)
        self.label_84 = QLabel(self.frame_128)
        self.label_84.setObjectName(u"label_84")
        self.label_84.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_377.addWidget(self.label_84)


        self.horizontalLayout_376.addWidget(self.frame_128)


        self.horizontalLayout_369.addWidget(self.widget_262)


        self.verticalLayout_109.addWidget(self.widget_258)

        self.widget_263 = QWidget(self.widget_257)
        self.widget_263.setObjectName(u"widget_263")
        sizePolicy.setHeightForWidth(self.widget_263.sizePolicy().hasHeightForWidth())
        self.widget_263.setSizePolicy(sizePolicy)
        self.horizontalLayout_378 = QHBoxLayout(self.widget_263)
        self.horizontalLayout_378.setSpacing(0)
        self.horizontalLayout_378.setObjectName(u"horizontalLayout_378")
        self.horizontalLayout_378.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_10 = QScrollArea(self.widget_263)
        self.scrollArea_10.setObjectName(u"scrollArea_10")
        self.scrollArea_10.setWidgetResizable(True)
        self.scrollAreaWidgetContents_10 = QWidget()
        self.scrollAreaWidgetContents_10.setObjectName(u"scrollAreaWidgetContents_10")
        self.scrollAreaWidgetContents_10.setGeometry(QRect(0, 0, 928, 588))
        self.horizontalLayout_379 = QHBoxLayout(self.scrollAreaWidgetContents_10)
        self.horizontalLayout_379.setObjectName(u"horizontalLayout_379")
        self.widget_264 = QWidget(self.scrollAreaWidgetContents_10)
        self.widget_264.setObjectName(u"widget_264")
        self.horizontalLayout_380 = QHBoxLayout(self.widget_264)
        self.horizontalLayout_380.setSpacing(0)
        self.horizontalLayout_380.setObjectName(u"horizontalLayout_380")
        self.horizontalLayout_380.setContentsMargins(0, 0, 0, 0)
        self.widget_265 = QWidget(self.widget_264)
        self.widget_265.setObjectName(u"widget_265")
        self.widget_265.setMaximumSize(QSize(400, 200))
        self.verticalLayout_110 = QVBoxLayout(self.widget_265)
        self.verticalLayout_110.setSpacing(0)
        self.verticalLayout_110.setObjectName(u"verticalLayout_110")
        self.verticalLayout_110.setContentsMargins(0, 0, 0, 0)
        self.widget_266 = QWidget(self.widget_265)
        self.widget_266.setObjectName(u"widget_266")
        self.horizontalLayout_381 = QHBoxLayout(self.widget_266)
        self.horizontalLayout_381.setSpacing(0)
        self.horizontalLayout_381.setObjectName(u"horizontalLayout_381")
        self.horizontalLayout_381.setContentsMargins(0, 0, 0, 0)
        self.frame_129 = QFrame(self.widget_266)
        self.frame_129.setObjectName(u"frame_129")
        self.frame_129.setFrameShape(QFrame.StyledPanel)
        self.frame_129.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_382 = QHBoxLayout(self.frame_129)
        self.horizontalLayout_382.setSpacing(0)
        self.horizontalLayout_382.setObjectName(u"horizontalLayout_382")
        self.horizontalLayout_382.setContentsMargins(0, 0, 0, 0)
        self.label_85 = QLabel(self.frame_129)
        self.label_85.setObjectName(u"label_85")
        self.label_85.setMinimumSize(QSize(150, 150))
        self.label_85.setMaximumSize(QSize(150, 150))
        self.label_85.setPixmap(QPixmap(u":/images/resources/images/NotAnyThreats.png"))
        self.label_85.setScaledContents(True)

        self.horizontalLayout_382.addWidget(self.label_85)


        self.horizontalLayout_381.addWidget(self.frame_129)


        self.verticalLayout_110.addWidget(self.widget_266)

        self.widget_267 = QWidget(self.widget_265)
        self.widget_267.setObjectName(u"widget_267")
        self.horizontalLayout_383 = QHBoxLayout(self.widget_267)
        self.horizontalLayout_383.setSpacing(0)
        self.horizontalLayout_383.setObjectName(u"horizontalLayout_383")
        self.horizontalLayout_383.setContentsMargins(0, 0, 0, 0)
        self.frame_130 = QFrame(self.widget_267)
        self.frame_130.setObjectName(u"frame_130")
        self.frame_130.setFrameShape(QFrame.StyledPanel)
        self.frame_130.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_384 = QHBoxLayout(self.frame_130)
        self.horizontalLayout_384.setSpacing(0)
        self.horizontalLayout_384.setObjectName(u"horizontalLayout_384")
        self.horizontalLayout_384.setContentsMargins(0, 0, 0, 0)
        self.label_86 = QLabel(self.frame_130)
        self.label_86.setObjectName(u"label_86")
        self.label_86.setStyleSheet(u"color:  rgb(126, 34, 206);\n"
"font-weight : bold;\n"
"font-size: 16px;")
        self.label_86.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_384.addWidget(self.label_86)


        self.horizontalLayout_383.addWidget(self.frame_130)


        self.verticalLayout_110.addWidget(self.widget_267)


        self.horizontalLayout_380.addWidget(self.widget_265)


        self.horizontalLayout_379.addWidget(self.widget_264)

        self.scrollArea_10.setWidget(self.scrollAreaWidgetContents_10)

        self.horizontalLayout_378.addWidget(self.scrollArea_10)


        self.verticalLayout_109.addWidget(self.widget_263)


        self.verticalLayout_108.addWidget(self.widget_257)


        self.horizontalLayout_385.addWidget(self.widget_253)

        self.stackedWidget_7.addWidget(self.FullSystemScanThreatsPage)
        self.DirectoryScanThreatsPage = QWidget()
        self.DirectoryScanThreatsPage.setObjectName(u"DirectoryScanThreatsPage")
        self.horizontalLayout_407 = QHBoxLayout(self.DirectoryScanThreatsPage)
        self.horizontalLayout_407.setObjectName(u"horizontalLayout_407")
        self.widget_268 = QWidget(self.DirectoryScanThreatsPage)
        self.widget_268.setObjectName(u"widget_268")
        self.widget_268.setMinimumSize(QSize(0, 50))
        self.verticalLayout_111 = QVBoxLayout(self.widget_268)
        self.verticalLayout_111.setSpacing(0)
        self.verticalLayout_111.setObjectName(u"verticalLayout_111")
        self.verticalLayout_111.setContentsMargins(0, 0, 0, 0)
        self.widget_269 = QWidget(self.widget_268)
        self.widget_269.setObjectName(u"widget_269")
        self.widget_269.setMinimumSize(QSize(0, 50))
        self.widget_269.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_386 = QHBoxLayout(self.widget_269)
        self.horizontalLayout_386.setSpacing(0)
        self.horizontalLayout_386.setObjectName(u"horizontalLayout_386")
        self.horizontalLayout_386.setContentsMargins(0, 0, 0, 0)
        self.widget_270 = QWidget(self.widget_269)
        self.widget_270.setObjectName(u"widget_270")
        self.widget_270.setMinimumSize(QSize(200, 0))
        self.widget_270.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_387 = QHBoxLayout(self.widget_270)
        self.horizontalLayout_387.setSpacing(0)
        self.horizontalLayout_387.setObjectName(u"horizontalLayout_387")
        self.horizontalLayout_387.setContentsMargins(0, 0, 0, 0)
        self.frame_131 = QFrame(self.widget_270)
        self.frame_131.setObjectName(u"frame_131")
        self.frame_131.setFrameShape(QFrame.StyledPanel)
        self.frame_131.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_388 = QHBoxLayout(self.frame_131)
        self.horizontalLayout_388.setSpacing(0)
        self.horizontalLayout_388.setObjectName(u"horizontalLayout_388")
        self.horizontalLayout_388.setContentsMargins(0, 0, 0, 0)
        self.pushButton_27 = QPushButton(self.frame_131)
        self.pushButton_27.setObjectName(u"pushButton_27")
        self.pushButton_27.setIcon(icon18)
        self.pushButton_27.setIconSize(QSize(24, 24))

        self.horizontalLayout_388.addWidget(self.pushButton_27)


        self.horizontalLayout_387.addWidget(self.frame_131)


        self.horizontalLayout_386.addWidget(self.widget_270, 0, Qt.AlignLeft)

        self.widget_271 = QWidget(self.widget_269)
        self.widget_271.setObjectName(u"widget_271")
        self.widget_271.setMinimumSize(QSize(235, 0))
        self.widget_271.setMaximumSize(QSize(235, 16777215))
        self.horizontalLayout_389 = QHBoxLayout(self.widget_271)
        self.horizontalLayout_389.setSpacing(0)
        self.horizontalLayout_389.setObjectName(u"horizontalLayout_389")
        self.horizontalLayout_389.setContentsMargins(0, 0, 0, 0)
        self.frame_132 = QFrame(self.widget_271)
        self.frame_132.setObjectName(u"frame_132")
        self.frame_132.setFrameShape(QFrame.StyledPanel)
        self.frame_132.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_390 = QHBoxLayout(self.frame_132)
        self.horizontalLayout_390.setSpacing(0)
        self.horizontalLayout_390.setObjectName(u"horizontalLayout_390")
        self.horizontalLayout_390.setContentsMargins(0, 0, 0, 0)
        self.pushButton_28 = QPushButton(self.frame_132)
        self.pushButton_28.setObjectName(u"pushButton_28")
        self.pushButton_28.setIcon(icon19)
        self.pushButton_28.setIconSize(QSize(24, 24))

        self.horizontalLayout_390.addWidget(self.pushButton_28)


        self.horizontalLayout_389.addWidget(self.frame_132)


        self.horizontalLayout_386.addWidget(self.widget_271, 0, Qt.AlignRight)


        self.verticalLayout_111.addWidget(self.widget_269)

        self.widget_272 = QWidget(self.widget_268)
        self.widget_272.setObjectName(u"widget_272")
        sizePolicy.setHeightForWidth(self.widget_272.sizePolicy().hasHeightForWidth())
        self.widget_272.setSizePolicy(sizePolicy)
        self.verticalLayout_112 = QVBoxLayout(self.widget_272)
        self.verticalLayout_112.setSpacing(0)
        self.verticalLayout_112.setObjectName(u"verticalLayout_112")
        self.verticalLayout_112.setContentsMargins(0, 0, 0, 0)
        self.widget_273 = QWidget(self.widget_272)
        self.widget_273.setObjectName(u"widget_273")
        self.widget_273.setMinimumSize(QSize(0, 40))
        self.widget_273.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_391 = QHBoxLayout(self.widget_273)
        self.horizontalLayout_391.setSpacing(0)
        self.horizontalLayout_391.setObjectName(u"horizontalLayout_391")
        self.horizontalLayout_391.setContentsMargins(0, 0, 0, 0)
        self.widget_274 = QWidget(self.widget_273)
        self.widget_274.setObjectName(u"widget_274")
        self.widget_274.setMinimumSize(QSize(100, 0))
        self.widget_274.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_392 = QHBoxLayout(self.widget_274)
        self.horizontalLayout_392.setSpacing(0)
        self.horizontalLayout_392.setObjectName(u"horizontalLayout_392")
        self.horizontalLayout_392.setContentsMargins(0, 0, 0, 0)
        self.frame_133 = QFrame(self.widget_274)
        self.frame_133.setObjectName(u"frame_133")
        self.frame_133.setFrameShape(QFrame.StyledPanel)
        self.frame_133.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_393 = QHBoxLayout(self.frame_133)
        self.horizontalLayout_393.setSpacing(0)
        self.horizontalLayout_393.setObjectName(u"horizontalLayout_393")
        self.horizontalLayout_393.setContentsMargins(0, 0, 0, 0)
        self.label_87 = QLabel(self.frame_133)
        self.label_87.setObjectName(u"label_87")
        self.label_87.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_393.addWidget(self.label_87)


        self.horizontalLayout_392.addWidget(self.frame_133)


        self.horizontalLayout_391.addWidget(self.widget_274)

        self.widget_275 = QWidget(self.widget_273)
        self.widget_275.setObjectName(u"widget_275")
        sizePolicy2.setHeightForWidth(self.widget_275.sizePolicy().hasHeightForWidth())
        self.widget_275.setSizePolicy(sizePolicy2)
        self.horizontalLayout_394 = QHBoxLayout(self.widget_275)
        self.horizontalLayout_394.setSpacing(0)
        self.horizontalLayout_394.setObjectName(u"horizontalLayout_394")
        self.horizontalLayout_394.setContentsMargins(0, 0, 0, 0)
        self.frame_134 = QFrame(self.widget_275)
        self.frame_134.setObjectName(u"frame_134")
        self.frame_134.setFrameShape(QFrame.StyledPanel)
        self.frame_134.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_395 = QHBoxLayout(self.frame_134)
        self.horizontalLayout_395.setSpacing(0)
        self.horizontalLayout_395.setObjectName(u"horizontalLayout_395")
        self.horizontalLayout_395.setContentsMargins(0, 0, 0, 0)
        self.label_88 = QLabel(self.frame_134)
        self.label_88.setObjectName(u"label_88")
        self.label_88.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_395.addWidget(self.label_88)


        self.horizontalLayout_394.addWidget(self.frame_134)


        self.horizontalLayout_391.addWidget(self.widget_275)

        self.widget_276 = QWidget(self.widget_273)
        self.widget_276.setObjectName(u"widget_276")
        sizePolicy2.setHeightForWidth(self.widget_276.sizePolicy().hasHeightForWidth())
        self.widget_276.setSizePolicy(sizePolicy2)
        self.horizontalLayout_396 = QHBoxLayout(self.widget_276)
        self.horizontalLayout_396.setSpacing(0)
        self.horizontalLayout_396.setObjectName(u"horizontalLayout_396")
        self.horizontalLayout_396.setContentsMargins(0, 0, 0, 0)
        self.frame_135 = QFrame(self.widget_276)
        self.frame_135.setObjectName(u"frame_135")
        self.frame_135.setFrameShape(QFrame.StyledPanel)
        self.frame_135.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_397 = QHBoxLayout(self.frame_135)
        self.horizontalLayout_397.setSpacing(0)
        self.horizontalLayout_397.setObjectName(u"horizontalLayout_397")
        self.horizontalLayout_397.setContentsMargins(0, 0, 0, 0)
        self.label_89 = QLabel(self.frame_135)
        self.label_89.setObjectName(u"label_89")
        self.label_89.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_397.addWidget(self.label_89)


        self.horizontalLayout_396.addWidget(self.frame_135)


        self.horizontalLayout_391.addWidget(self.widget_276)

        self.widget_277 = QWidget(self.widget_273)
        self.widget_277.setObjectName(u"widget_277")
        self.widget_277.setMinimumSize(QSize(120, 0))
        self.widget_277.setMaximumSize(QSize(120, 16777215))
        self.horizontalLayout_398 = QHBoxLayout(self.widget_277)
        self.horizontalLayout_398.setSpacing(0)
        self.horizontalLayout_398.setObjectName(u"horizontalLayout_398")
        self.horizontalLayout_398.setContentsMargins(0, 0, 0, 0)
        self.frame_136 = QFrame(self.widget_277)
        self.frame_136.setObjectName(u"frame_136")
        self.frame_136.setFrameShape(QFrame.StyledPanel)
        self.frame_136.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_399 = QHBoxLayout(self.frame_136)
        self.horizontalLayout_399.setSpacing(0)
        self.horizontalLayout_399.setObjectName(u"horizontalLayout_399")
        self.horizontalLayout_399.setContentsMargins(0, 0, 0, 0)
        self.label_90 = QLabel(self.frame_136)
        self.label_90.setObjectName(u"label_90")
        self.label_90.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_399.addWidget(self.label_90)


        self.horizontalLayout_398.addWidget(self.frame_136)


        self.horizontalLayout_391.addWidget(self.widget_277)


        self.verticalLayout_112.addWidget(self.widget_273)

        self.widget_278 = QWidget(self.widget_272)
        self.widget_278.setObjectName(u"widget_278")
        sizePolicy.setHeightForWidth(self.widget_278.sizePolicy().hasHeightForWidth())
        self.widget_278.setSizePolicy(sizePolicy)
        self.horizontalLayout_400 = QHBoxLayout(self.widget_278)
        self.horizontalLayout_400.setSpacing(0)
        self.horizontalLayout_400.setObjectName(u"horizontalLayout_400")
        self.horizontalLayout_400.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_11 = QScrollArea(self.widget_278)
        self.scrollArea_11.setObjectName(u"scrollArea_11")
        self.scrollArea_11.setWidgetResizable(True)
        self.scrollAreaWidgetContents_11 = QWidget()
        self.scrollAreaWidgetContents_11.setObjectName(u"scrollAreaWidgetContents_11")
        self.scrollAreaWidgetContents_11.setGeometry(QRect(0, 0, 928, 588))
        self.horizontalLayout_401 = QHBoxLayout(self.scrollAreaWidgetContents_11)
        self.horizontalLayout_401.setObjectName(u"horizontalLayout_401")
        self.widget_279 = QWidget(self.scrollAreaWidgetContents_11)
        self.widget_279.setObjectName(u"widget_279")
        self.horizontalLayout_402 = QHBoxLayout(self.widget_279)
        self.horizontalLayout_402.setSpacing(0)
        self.horizontalLayout_402.setObjectName(u"horizontalLayout_402")
        self.horizontalLayout_402.setContentsMargins(0, 0, 0, 0)
        self.widget_280 = QWidget(self.widget_279)
        self.widget_280.setObjectName(u"widget_280")
        self.widget_280.setMaximumSize(QSize(400, 200))
        self.verticalLayout_113 = QVBoxLayout(self.widget_280)
        self.verticalLayout_113.setSpacing(0)
        self.verticalLayout_113.setObjectName(u"verticalLayout_113")
        self.verticalLayout_113.setContentsMargins(0, 0, 0, 0)
        self.widget_281 = QWidget(self.widget_280)
        self.widget_281.setObjectName(u"widget_281")
        self.horizontalLayout_403 = QHBoxLayout(self.widget_281)
        self.horizontalLayout_403.setSpacing(0)
        self.horizontalLayout_403.setObjectName(u"horizontalLayout_403")
        self.horizontalLayout_403.setContentsMargins(0, 0, 0, 0)
        self.frame_137 = QFrame(self.widget_281)
        self.frame_137.setObjectName(u"frame_137")
        self.frame_137.setFrameShape(QFrame.StyledPanel)
        self.frame_137.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_404 = QHBoxLayout(self.frame_137)
        self.horizontalLayout_404.setSpacing(0)
        self.horizontalLayout_404.setObjectName(u"horizontalLayout_404")
        self.horizontalLayout_404.setContentsMargins(0, 0, 0, 0)
        self.label_91 = QLabel(self.frame_137)
        self.label_91.setObjectName(u"label_91")
        self.label_91.setMinimumSize(QSize(150, 150))
        self.label_91.setMaximumSize(QSize(150, 150))
        self.label_91.setPixmap(QPixmap(u":/images/resources/images/NotAnyThreats.png"))
        self.label_91.setScaledContents(True)

        self.horizontalLayout_404.addWidget(self.label_91)


        self.horizontalLayout_403.addWidget(self.frame_137)


        self.verticalLayout_113.addWidget(self.widget_281)

        self.widget_282 = QWidget(self.widget_280)
        self.widget_282.setObjectName(u"widget_282")
        self.horizontalLayout_405 = QHBoxLayout(self.widget_282)
        self.horizontalLayout_405.setSpacing(0)
        self.horizontalLayout_405.setObjectName(u"horizontalLayout_405")
        self.horizontalLayout_405.setContentsMargins(0, 0, 0, 0)
        self.frame_138 = QFrame(self.widget_282)
        self.frame_138.setObjectName(u"frame_138")
        self.frame_138.setFrameShape(QFrame.StyledPanel)
        self.frame_138.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_406 = QHBoxLayout(self.frame_138)
        self.horizontalLayout_406.setSpacing(0)
        self.horizontalLayout_406.setObjectName(u"horizontalLayout_406")
        self.horizontalLayout_406.setContentsMargins(0, 0, 0, 0)
        self.label_92 = QLabel(self.frame_138)
        self.label_92.setObjectName(u"label_92")
        self.label_92.setStyleSheet(u"color:  rgb(126, 34, 206);\n"
"font-weight : bold;\n"
"font-size: 16px;")
        self.label_92.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_406.addWidget(self.label_92)


        self.horizontalLayout_405.addWidget(self.frame_138)


        self.verticalLayout_113.addWidget(self.widget_282)


        self.horizontalLayout_402.addWidget(self.widget_280)


        self.horizontalLayout_401.addWidget(self.widget_279)

        self.scrollArea_11.setWidget(self.scrollAreaWidgetContents_11)

        self.horizontalLayout_400.addWidget(self.scrollArea_11)


        self.verticalLayout_112.addWidget(self.widget_278)


        self.verticalLayout_111.addWidget(self.widget_272)


        self.horizontalLayout_407.addWidget(self.widget_268)

        self.stackedWidget_7.addWidget(self.DirectoryScanThreatsPage)
        self.FileScanThreatsPage = QWidget()
        self.FileScanThreatsPage.setObjectName(u"FileScanThreatsPage")
        self.horizontalLayout_429 = QHBoxLayout(self.FileScanThreatsPage)
        self.horizontalLayout_429.setObjectName(u"horizontalLayout_429")
        self.widget_283 = QWidget(self.FileScanThreatsPage)
        self.widget_283.setObjectName(u"widget_283")
        self.widget_283.setMinimumSize(QSize(0, 50))
        self.verticalLayout_114 = QVBoxLayout(self.widget_283)
        self.verticalLayout_114.setSpacing(0)
        self.verticalLayout_114.setObjectName(u"verticalLayout_114")
        self.verticalLayout_114.setContentsMargins(0, 0, 0, 0)
        self.widget_284 = QWidget(self.widget_283)
        self.widget_284.setObjectName(u"widget_284")
        self.widget_284.setMinimumSize(QSize(0, 50))
        self.widget_284.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_408 = QHBoxLayout(self.widget_284)
        self.horizontalLayout_408.setSpacing(0)
        self.horizontalLayout_408.setObjectName(u"horizontalLayout_408")
        self.horizontalLayout_408.setContentsMargins(0, 0, 0, 0)
        self.widget_285 = QWidget(self.widget_284)
        self.widget_285.setObjectName(u"widget_285")
        self.widget_285.setMinimumSize(QSize(200, 0))
        self.widget_285.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_409 = QHBoxLayout(self.widget_285)
        self.horizontalLayout_409.setSpacing(0)
        self.horizontalLayout_409.setObjectName(u"horizontalLayout_409")
        self.horizontalLayout_409.setContentsMargins(0, 0, 0, 0)
        self.frame_139 = QFrame(self.widget_285)
        self.frame_139.setObjectName(u"frame_139")
        self.frame_139.setFrameShape(QFrame.StyledPanel)
        self.frame_139.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_410 = QHBoxLayout(self.frame_139)
        self.horizontalLayout_410.setSpacing(0)
        self.horizontalLayout_410.setObjectName(u"horizontalLayout_410")
        self.horizontalLayout_410.setContentsMargins(0, 0, 0, 0)
        self.pushButton_29 = QPushButton(self.frame_139)
        self.pushButton_29.setObjectName(u"pushButton_29")
        self.pushButton_29.setIcon(icon18)
        self.pushButton_29.setIconSize(QSize(24, 24))

        self.horizontalLayout_410.addWidget(self.pushButton_29)


        self.horizontalLayout_409.addWidget(self.frame_139)


        self.horizontalLayout_408.addWidget(self.widget_285, 0, Qt.AlignLeft)

        self.widget_286 = QWidget(self.widget_284)
        self.widget_286.setObjectName(u"widget_286")
        self.widget_286.setMinimumSize(QSize(235, 0))
        self.widget_286.setMaximumSize(QSize(235, 16777215))
        self.horizontalLayout_411 = QHBoxLayout(self.widget_286)
        self.horizontalLayout_411.setSpacing(0)
        self.horizontalLayout_411.setObjectName(u"horizontalLayout_411")
        self.horizontalLayout_411.setContentsMargins(0, 0, 0, 0)
        self.frame_140 = QFrame(self.widget_286)
        self.frame_140.setObjectName(u"frame_140")
        self.frame_140.setFrameShape(QFrame.StyledPanel)
        self.frame_140.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_412 = QHBoxLayout(self.frame_140)
        self.horizontalLayout_412.setSpacing(0)
        self.horizontalLayout_412.setObjectName(u"horizontalLayout_412")
        self.horizontalLayout_412.setContentsMargins(0, 0, 0, 0)
        self.pushButton_30 = QPushButton(self.frame_140)
        self.pushButton_30.setObjectName(u"pushButton_30")
        self.pushButton_30.setIcon(icon19)
        self.pushButton_30.setIconSize(QSize(24, 24))

        self.horizontalLayout_412.addWidget(self.pushButton_30)


        self.horizontalLayout_411.addWidget(self.frame_140)


        self.horizontalLayout_408.addWidget(self.widget_286, 0, Qt.AlignRight)


        self.verticalLayout_114.addWidget(self.widget_284)

        self.widget_287 = QWidget(self.widget_283)
        self.widget_287.setObjectName(u"widget_287")
        sizePolicy.setHeightForWidth(self.widget_287.sizePolicy().hasHeightForWidth())
        self.widget_287.setSizePolicy(sizePolicy)
        self.verticalLayout_115 = QVBoxLayout(self.widget_287)
        self.verticalLayout_115.setSpacing(0)
        self.verticalLayout_115.setObjectName(u"verticalLayout_115")
        self.verticalLayout_115.setContentsMargins(0, 0, 0, 0)
        self.widget_288 = QWidget(self.widget_287)
        self.widget_288.setObjectName(u"widget_288")
        self.widget_288.setMinimumSize(QSize(0, 40))
        self.widget_288.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_413 = QHBoxLayout(self.widget_288)
        self.horizontalLayout_413.setSpacing(0)
        self.horizontalLayout_413.setObjectName(u"horizontalLayout_413")
        self.horizontalLayout_413.setContentsMargins(0, 0, 0, 0)
        self.widget_289 = QWidget(self.widget_288)
        self.widget_289.setObjectName(u"widget_289")
        self.widget_289.setMinimumSize(QSize(100, 0))
        self.widget_289.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_414 = QHBoxLayout(self.widget_289)
        self.horizontalLayout_414.setSpacing(0)
        self.horizontalLayout_414.setObjectName(u"horizontalLayout_414")
        self.horizontalLayout_414.setContentsMargins(0, 0, 0, 0)
        self.frame_141 = QFrame(self.widget_289)
        self.frame_141.setObjectName(u"frame_141")
        self.frame_141.setFrameShape(QFrame.StyledPanel)
        self.frame_141.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_415 = QHBoxLayout(self.frame_141)
        self.horizontalLayout_415.setSpacing(0)
        self.horizontalLayout_415.setObjectName(u"horizontalLayout_415")
        self.horizontalLayout_415.setContentsMargins(0, 0, 0, 0)
        self.label_93 = QLabel(self.frame_141)
        self.label_93.setObjectName(u"label_93")
        self.label_93.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_415.addWidget(self.label_93)


        self.horizontalLayout_414.addWidget(self.frame_141)


        self.horizontalLayout_413.addWidget(self.widget_289)

        self.widget_290 = QWidget(self.widget_288)
        self.widget_290.setObjectName(u"widget_290")
        sizePolicy2.setHeightForWidth(self.widget_290.sizePolicy().hasHeightForWidth())
        self.widget_290.setSizePolicy(sizePolicy2)
        self.horizontalLayout_416 = QHBoxLayout(self.widget_290)
        self.horizontalLayout_416.setSpacing(0)
        self.horizontalLayout_416.setObjectName(u"horizontalLayout_416")
        self.horizontalLayout_416.setContentsMargins(0, 0, 0, 0)
        self.frame_142 = QFrame(self.widget_290)
        self.frame_142.setObjectName(u"frame_142")
        self.frame_142.setFrameShape(QFrame.StyledPanel)
        self.frame_142.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_417 = QHBoxLayout(self.frame_142)
        self.horizontalLayout_417.setSpacing(0)
        self.horizontalLayout_417.setObjectName(u"horizontalLayout_417")
        self.horizontalLayout_417.setContentsMargins(0, 0, 0, 0)
        self.label_94 = QLabel(self.frame_142)
        self.label_94.setObjectName(u"label_94")
        self.label_94.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_417.addWidget(self.label_94)


        self.horizontalLayout_416.addWidget(self.frame_142)


        self.horizontalLayout_413.addWidget(self.widget_290)

        self.widget_291 = QWidget(self.widget_288)
        self.widget_291.setObjectName(u"widget_291")
        sizePolicy2.setHeightForWidth(self.widget_291.sizePolicy().hasHeightForWidth())
        self.widget_291.setSizePolicy(sizePolicy2)
        self.horizontalLayout_418 = QHBoxLayout(self.widget_291)
        self.horizontalLayout_418.setSpacing(0)
        self.horizontalLayout_418.setObjectName(u"horizontalLayout_418")
        self.horizontalLayout_418.setContentsMargins(0, 0, 0, 0)
        self.frame_143 = QFrame(self.widget_291)
        self.frame_143.setObjectName(u"frame_143")
        self.frame_143.setFrameShape(QFrame.StyledPanel)
        self.frame_143.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_419 = QHBoxLayout(self.frame_143)
        self.horizontalLayout_419.setSpacing(0)
        self.horizontalLayout_419.setObjectName(u"horizontalLayout_419")
        self.horizontalLayout_419.setContentsMargins(0, 0, 0, 0)
        self.label_95 = QLabel(self.frame_143)
        self.label_95.setObjectName(u"label_95")
        self.label_95.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_419.addWidget(self.label_95)


        self.horizontalLayout_418.addWidget(self.frame_143)


        self.horizontalLayout_413.addWidget(self.widget_291)

        self.widget_292 = QWidget(self.widget_288)
        self.widget_292.setObjectName(u"widget_292")
        self.widget_292.setMinimumSize(QSize(120, 0))
        self.widget_292.setMaximumSize(QSize(120, 16777215))
        self.horizontalLayout_420 = QHBoxLayout(self.widget_292)
        self.horizontalLayout_420.setSpacing(0)
        self.horizontalLayout_420.setObjectName(u"horizontalLayout_420")
        self.horizontalLayout_420.setContentsMargins(0, 0, 0, 0)
        self.frame_144 = QFrame(self.widget_292)
        self.frame_144.setObjectName(u"frame_144")
        self.frame_144.setFrameShape(QFrame.StyledPanel)
        self.frame_144.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_421 = QHBoxLayout(self.frame_144)
        self.horizontalLayout_421.setSpacing(0)
        self.horizontalLayout_421.setObjectName(u"horizontalLayout_421")
        self.horizontalLayout_421.setContentsMargins(0, 0, 0, 0)
        self.label_96 = QLabel(self.frame_144)
        self.label_96.setObjectName(u"label_96")
        self.label_96.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_421.addWidget(self.label_96)


        self.horizontalLayout_420.addWidget(self.frame_144)


        self.horizontalLayout_413.addWidget(self.widget_292)


        self.verticalLayout_115.addWidget(self.widget_288)

        self.widget_293 = QWidget(self.widget_287)
        self.widget_293.setObjectName(u"widget_293")
        sizePolicy.setHeightForWidth(self.widget_293.sizePolicy().hasHeightForWidth())
        self.widget_293.setSizePolicy(sizePolicy)
        self.horizontalLayout_422 = QHBoxLayout(self.widget_293)
        self.horizontalLayout_422.setSpacing(0)
        self.horizontalLayout_422.setObjectName(u"horizontalLayout_422")
        self.horizontalLayout_422.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_12 = QScrollArea(self.widget_293)
        self.scrollArea_12.setObjectName(u"scrollArea_12")
        self.scrollArea_12.setWidgetResizable(True)
        self.scrollAreaWidgetContents_12 = QWidget()
        self.scrollAreaWidgetContents_12.setObjectName(u"scrollAreaWidgetContents_12")
        self.scrollAreaWidgetContents_12.setGeometry(QRect(0, 0, 928, 588))
        self.horizontalLayout_423 = QHBoxLayout(self.scrollAreaWidgetContents_12)
        self.horizontalLayout_423.setObjectName(u"horizontalLayout_423")
        self.widget_294 = QWidget(self.scrollAreaWidgetContents_12)
        self.widget_294.setObjectName(u"widget_294")
        self.horizontalLayout_424 = QHBoxLayout(self.widget_294)
        self.horizontalLayout_424.setSpacing(0)
        self.horizontalLayout_424.setObjectName(u"horizontalLayout_424")
        self.horizontalLayout_424.setContentsMargins(0, 0, 0, 0)
        self.widget_295 = QWidget(self.widget_294)
        self.widget_295.setObjectName(u"widget_295")
        self.widget_295.setMaximumSize(QSize(400, 200))
        self.verticalLayout_116 = QVBoxLayout(self.widget_295)
        self.verticalLayout_116.setSpacing(0)
        self.verticalLayout_116.setObjectName(u"verticalLayout_116")
        self.verticalLayout_116.setContentsMargins(0, 0, 0, 0)
        self.widget_296 = QWidget(self.widget_295)
        self.widget_296.setObjectName(u"widget_296")
        self.horizontalLayout_425 = QHBoxLayout(self.widget_296)
        self.horizontalLayout_425.setSpacing(0)
        self.horizontalLayout_425.setObjectName(u"horizontalLayout_425")
        self.horizontalLayout_425.setContentsMargins(0, 0, 0, 0)
        self.frame_145 = QFrame(self.widget_296)
        self.frame_145.setObjectName(u"frame_145")
        self.frame_145.setFrameShape(QFrame.StyledPanel)
        self.frame_145.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_426 = QHBoxLayout(self.frame_145)
        self.horizontalLayout_426.setSpacing(0)
        self.horizontalLayout_426.setObjectName(u"horizontalLayout_426")
        self.horizontalLayout_426.setContentsMargins(0, 0, 0, 0)
        self.label_97 = QLabel(self.frame_145)
        self.label_97.setObjectName(u"label_97")
        self.label_97.setMinimumSize(QSize(150, 150))
        self.label_97.setMaximumSize(QSize(150, 150))
        self.label_97.setPixmap(QPixmap(u":/images/resources/images/NotAnyThreats.png"))
        self.label_97.setScaledContents(True)

        self.horizontalLayout_426.addWidget(self.label_97)


        self.horizontalLayout_425.addWidget(self.frame_145)


        self.verticalLayout_116.addWidget(self.widget_296)

        self.widget_297 = QWidget(self.widget_295)
        self.widget_297.setObjectName(u"widget_297")
        self.horizontalLayout_427 = QHBoxLayout(self.widget_297)
        self.horizontalLayout_427.setSpacing(0)
        self.horizontalLayout_427.setObjectName(u"horizontalLayout_427")
        self.horizontalLayout_427.setContentsMargins(0, 0, 0, 0)
        self.frame_146 = QFrame(self.widget_297)
        self.frame_146.setObjectName(u"frame_146")
        self.frame_146.setFrameShape(QFrame.StyledPanel)
        self.frame_146.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_428 = QHBoxLayout(self.frame_146)
        self.horizontalLayout_428.setSpacing(0)
        self.horizontalLayout_428.setObjectName(u"horizontalLayout_428")
        self.horizontalLayout_428.setContentsMargins(0, 0, 0, 0)
        self.label_98 = QLabel(self.frame_146)
        self.label_98.setObjectName(u"label_98")
        self.label_98.setStyleSheet(u"color:  rgb(126, 34, 206);\n"
"font-weight : bold;\n"
"font-size: 16px;")
        self.label_98.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_428.addWidget(self.label_98)


        self.horizontalLayout_427.addWidget(self.frame_146)


        self.verticalLayout_116.addWidget(self.widget_297)


        self.horizontalLayout_424.addWidget(self.widget_295)


        self.horizontalLayout_423.addWidget(self.widget_294)

        self.scrollArea_12.setWidget(self.scrollAreaWidgetContents_12)

        self.horizontalLayout_422.addWidget(self.scrollArea_12)


        self.verticalLayout_115.addWidget(self.widget_293)


        self.verticalLayout_114.addWidget(self.widget_287)


        self.horizontalLayout_429.addWidget(self.widget_283)

        self.stackedWidget_7.addWidget(self.FileScanThreatsPage)
        self.RealTimeScanThreatsPage = QWidget()
        self.RealTimeScanThreatsPage.setObjectName(u"RealTimeScanThreatsPage")
        self.horizontalLayout_451 = QHBoxLayout(self.RealTimeScanThreatsPage)
        self.horizontalLayout_451.setObjectName(u"horizontalLayout_451")
        self.widget_298 = QWidget(self.RealTimeScanThreatsPage)
        self.widget_298.setObjectName(u"widget_298")
        self.widget_298.setMinimumSize(QSize(0, 50))
        self.verticalLayout_117 = QVBoxLayout(self.widget_298)
        self.verticalLayout_117.setSpacing(0)
        self.verticalLayout_117.setObjectName(u"verticalLayout_117")
        self.verticalLayout_117.setContentsMargins(0, 0, 0, 0)
        self.widget_299 = QWidget(self.widget_298)
        self.widget_299.setObjectName(u"widget_299")
        self.widget_299.setMinimumSize(QSize(0, 50))
        self.widget_299.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_430 = QHBoxLayout(self.widget_299)
        self.horizontalLayout_430.setSpacing(0)
        self.horizontalLayout_430.setObjectName(u"horizontalLayout_430")
        self.horizontalLayout_430.setContentsMargins(0, 0, 0, 0)
        self.widget_300 = QWidget(self.widget_299)
        self.widget_300.setObjectName(u"widget_300")
        self.widget_300.setMinimumSize(QSize(200, 0))
        self.widget_300.setMaximumSize(QSize(200, 16777215))
        self.horizontalLayout_431 = QHBoxLayout(self.widget_300)
        self.horizontalLayout_431.setSpacing(0)
        self.horizontalLayout_431.setObjectName(u"horizontalLayout_431")
        self.horizontalLayout_431.setContentsMargins(0, 0, 0, 0)
        self.frame_147 = QFrame(self.widget_300)
        self.frame_147.setObjectName(u"frame_147")
        self.frame_147.setFrameShape(QFrame.StyledPanel)
        self.frame_147.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_432 = QHBoxLayout(self.frame_147)
        self.horizontalLayout_432.setSpacing(0)
        self.horizontalLayout_432.setObjectName(u"horizontalLayout_432")
        self.horizontalLayout_432.setContentsMargins(0, 0, 0, 0)
        self.pushButton_31 = QPushButton(self.frame_147)
        self.pushButton_31.setObjectName(u"pushButton_31")
        self.pushButton_31.setIcon(icon18)
        self.pushButton_31.setIconSize(QSize(24, 24))

        self.horizontalLayout_432.addWidget(self.pushButton_31)


        self.horizontalLayout_431.addWidget(self.frame_147)


        self.horizontalLayout_430.addWidget(self.widget_300, 0, Qt.AlignLeft)

        self.widget_301 = QWidget(self.widget_299)
        self.widget_301.setObjectName(u"widget_301")
        self.widget_301.setMinimumSize(QSize(235, 0))
        self.widget_301.setMaximumSize(QSize(235, 16777215))
        self.horizontalLayout_433 = QHBoxLayout(self.widget_301)
        self.horizontalLayout_433.setSpacing(0)
        self.horizontalLayout_433.setObjectName(u"horizontalLayout_433")
        self.horizontalLayout_433.setContentsMargins(0, 0, 0, 0)
        self.frame_148 = QFrame(self.widget_301)
        self.frame_148.setObjectName(u"frame_148")
        self.frame_148.setFrameShape(QFrame.StyledPanel)
        self.frame_148.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_434 = QHBoxLayout(self.frame_148)
        self.horizontalLayout_434.setSpacing(0)
        self.horizontalLayout_434.setObjectName(u"horizontalLayout_434")
        self.horizontalLayout_434.setContentsMargins(0, 0, 0, 0)
        self.pushButton_32 = QPushButton(self.frame_148)
        self.pushButton_32.setObjectName(u"pushButton_32")
        self.pushButton_32.setIcon(icon19)
        self.pushButton_32.setIconSize(QSize(24, 24))

        self.horizontalLayout_434.addWidget(self.pushButton_32)


        self.horizontalLayout_433.addWidget(self.frame_148)


        self.horizontalLayout_430.addWidget(self.widget_301, 0, Qt.AlignRight)


        self.verticalLayout_117.addWidget(self.widget_299)

        self.widget_302 = QWidget(self.widget_298)
        self.widget_302.setObjectName(u"widget_302")
        sizePolicy.setHeightForWidth(self.widget_302.sizePolicy().hasHeightForWidth())
        self.widget_302.setSizePolicy(sizePolicy)
        self.verticalLayout_118 = QVBoxLayout(self.widget_302)
        self.verticalLayout_118.setSpacing(0)
        self.verticalLayout_118.setObjectName(u"verticalLayout_118")
        self.verticalLayout_118.setContentsMargins(0, 0, 0, 0)
        self.widget_303 = QWidget(self.widget_302)
        self.widget_303.setObjectName(u"widget_303")
        self.widget_303.setMinimumSize(QSize(0, 40))
        self.widget_303.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_435 = QHBoxLayout(self.widget_303)
        self.horizontalLayout_435.setSpacing(0)
        self.horizontalLayout_435.setObjectName(u"horizontalLayout_435")
        self.horizontalLayout_435.setContentsMargins(0, 0, 0, 0)
        self.widget_304 = QWidget(self.widget_303)
        self.widget_304.setObjectName(u"widget_304")
        self.widget_304.setMinimumSize(QSize(100, 0))
        self.widget_304.setMaximumSize(QSize(100, 16777215))
        self.horizontalLayout_436 = QHBoxLayout(self.widget_304)
        self.horizontalLayout_436.setSpacing(0)
        self.horizontalLayout_436.setObjectName(u"horizontalLayout_436")
        self.horizontalLayout_436.setContentsMargins(0, 0, 0, 0)
        self.frame_149 = QFrame(self.widget_304)
        self.frame_149.setObjectName(u"frame_149")
        self.frame_149.setFrameShape(QFrame.StyledPanel)
        self.frame_149.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_437 = QHBoxLayout(self.frame_149)
        self.horizontalLayout_437.setSpacing(0)
        self.horizontalLayout_437.setObjectName(u"horizontalLayout_437")
        self.horizontalLayout_437.setContentsMargins(0, 0, 0, 0)
        self.label_99 = QLabel(self.frame_149)
        self.label_99.setObjectName(u"label_99")
        self.label_99.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_437.addWidget(self.label_99)


        self.horizontalLayout_436.addWidget(self.frame_149)


        self.horizontalLayout_435.addWidget(self.widget_304)

        self.widget_305 = QWidget(self.widget_303)
        self.widget_305.setObjectName(u"widget_305")
        sizePolicy2.setHeightForWidth(self.widget_305.sizePolicy().hasHeightForWidth())
        self.widget_305.setSizePolicy(sizePolicy2)
        self.horizontalLayout_438 = QHBoxLayout(self.widget_305)
        self.horizontalLayout_438.setSpacing(0)
        self.horizontalLayout_438.setObjectName(u"horizontalLayout_438")
        self.horizontalLayout_438.setContentsMargins(0, 0, 0, 0)
        self.frame_150 = QFrame(self.widget_305)
        self.frame_150.setObjectName(u"frame_150")
        self.frame_150.setFrameShape(QFrame.StyledPanel)
        self.frame_150.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_439 = QHBoxLayout(self.frame_150)
        self.horizontalLayout_439.setSpacing(0)
        self.horizontalLayout_439.setObjectName(u"horizontalLayout_439")
        self.horizontalLayout_439.setContentsMargins(0, 0, 0, 0)
        self.label_100 = QLabel(self.frame_150)
        self.label_100.setObjectName(u"label_100")
        self.label_100.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_439.addWidget(self.label_100)


        self.horizontalLayout_438.addWidget(self.frame_150)


        self.horizontalLayout_435.addWidget(self.widget_305)

        self.widget_306 = QWidget(self.widget_303)
        self.widget_306.setObjectName(u"widget_306")
        sizePolicy2.setHeightForWidth(self.widget_306.sizePolicy().hasHeightForWidth())
        self.widget_306.setSizePolicy(sizePolicy2)
        self.horizontalLayout_440 = QHBoxLayout(self.widget_306)
        self.horizontalLayout_440.setSpacing(0)
        self.horizontalLayout_440.setObjectName(u"horizontalLayout_440")
        self.horizontalLayout_440.setContentsMargins(0, 0, 0, 0)
        self.frame_151 = QFrame(self.widget_306)
        self.frame_151.setObjectName(u"frame_151")
        self.frame_151.setFrameShape(QFrame.StyledPanel)
        self.frame_151.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_441 = QHBoxLayout(self.frame_151)
        self.horizontalLayout_441.setSpacing(0)
        self.horizontalLayout_441.setObjectName(u"horizontalLayout_441")
        self.horizontalLayout_441.setContentsMargins(0, 0, 0, 0)
        self.label_101 = QLabel(self.frame_151)
        self.label_101.setObjectName(u"label_101")
        self.label_101.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_441.addWidget(self.label_101)


        self.horizontalLayout_440.addWidget(self.frame_151)


        self.horizontalLayout_435.addWidget(self.widget_306)

        self.widget_307 = QWidget(self.widget_303)
        self.widget_307.setObjectName(u"widget_307")
        self.widget_307.setMinimumSize(QSize(120, 0))
        self.widget_307.setMaximumSize(QSize(120, 16777215))
        self.horizontalLayout_442 = QHBoxLayout(self.widget_307)
        self.horizontalLayout_442.setSpacing(0)
        self.horizontalLayout_442.setObjectName(u"horizontalLayout_442")
        self.horizontalLayout_442.setContentsMargins(0, 0, 0, 0)
        self.frame_152 = QFrame(self.widget_307)
        self.frame_152.setObjectName(u"frame_152")
        self.frame_152.setFrameShape(QFrame.StyledPanel)
        self.frame_152.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_443 = QHBoxLayout(self.frame_152)
        self.horizontalLayout_443.setSpacing(0)
        self.horizontalLayout_443.setObjectName(u"horizontalLayout_443")
        self.horizontalLayout_443.setContentsMargins(0, 0, 0, 0)
        self.label_102 = QLabel(self.frame_152)
        self.label_102.setObjectName(u"label_102")
        self.label_102.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_443.addWidget(self.label_102)


        self.horizontalLayout_442.addWidget(self.frame_152)


        self.horizontalLayout_435.addWidget(self.widget_307)


        self.verticalLayout_118.addWidget(self.widget_303)

        self.widget_308 = QWidget(self.widget_302)
        self.widget_308.setObjectName(u"widget_308")
        sizePolicy.setHeightForWidth(self.widget_308.sizePolicy().hasHeightForWidth())
        self.widget_308.setSizePolicy(sizePolicy)
        self.horizontalLayout_444 = QHBoxLayout(self.widget_308)
        self.horizontalLayout_444.setSpacing(0)
        self.horizontalLayout_444.setObjectName(u"horizontalLayout_444")
        self.horizontalLayout_444.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_13 = QScrollArea(self.widget_308)
        self.scrollArea_13.setObjectName(u"scrollArea_13")
        self.scrollArea_13.setWidgetResizable(True)
        self.scrollAreaWidgetContents_13 = QWidget()
        self.scrollAreaWidgetContents_13.setObjectName(u"scrollAreaWidgetContents_13")
        self.scrollAreaWidgetContents_13.setGeometry(QRect(0, 0, 928, 588))
        self.horizontalLayout_445 = QHBoxLayout(self.scrollAreaWidgetContents_13)
        self.horizontalLayout_445.setObjectName(u"horizontalLayout_445")
        self.widget_309 = QWidget(self.scrollAreaWidgetContents_13)
        self.widget_309.setObjectName(u"widget_309")
        self.horizontalLayout_446 = QHBoxLayout(self.widget_309)
        self.horizontalLayout_446.setSpacing(0)
        self.horizontalLayout_446.setObjectName(u"horizontalLayout_446")
        self.horizontalLayout_446.setContentsMargins(0, 0, 0, 0)
        self.widget_310 = QWidget(self.widget_309)
        self.widget_310.setObjectName(u"widget_310")
        self.widget_310.setMaximumSize(QSize(400, 200))
        self.verticalLayout_119 = QVBoxLayout(self.widget_310)
        self.verticalLayout_119.setSpacing(0)
        self.verticalLayout_119.setObjectName(u"verticalLayout_119")
        self.verticalLayout_119.setContentsMargins(0, 0, 0, 0)
        self.widget_311 = QWidget(self.widget_310)
        self.widget_311.setObjectName(u"widget_311")
        self.horizontalLayout_447 = QHBoxLayout(self.widget_311)
        self.horizontalLayout_447.setSpacing(0)
        self.horizontalLayout_447.setObjectName(u"horizontalLayout_447")
        self.horizontalLayout_447.setContentsMargins(0, 0, 0, 0)
        self.frame_153 = QFrame(self.widget_311)
        self.frame_153.setObjectName(u"frame_153")
        self.frame_153.setFrameShape(QFrame.StyledPanel)
        self.frame_153.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_448 = QHBoxLayout(self.frame_153)
        self.horizontalLayout_448.setSpacing(0)
        self.horizontalLayout_448.setObjectName(u"horizontalLayout_448")
        self.horizontalLayout_448.setContentsMargins(0, 0, 0, 0)
        self.label_103 = QLabel(self.frame_153)
        self.label_103.setObjectName(u"label_103")
        self.label_103.setMinimumSize(QSize(150, 150))
        self.label_103.setMaximumSize(QSize(150, 150))
        self.label_103.setPixmap(QPixmap(u":/images/resources/images/NotAnyThreats.png"))
        self.label_103.setScaledContents(True)

        self.horizontalLayout_448.addWidget(self.label_103)


        self.horizontalLayout_447.addWidget(self.frame_153)


        self.verticalLayout_119.addWidget(self.widget_311)

        self.widget_312 = QWidget(self.widget_310)
        self.widget_312.setObjectName(u"widget_312")
        self.horizontalLayout_449 = QHBoxLayout(self.widget_312)
        self.horizontalLayout_449.setSpacing(0)
        self.horizontalLayout_449.setObjectName(u"horizontalLayout_449")
        self.horizontalLayout_449.setContentsMargins(0, 0, 0, 0)
        self.frame_154 = QFrame(self.widget_312)
        self.frame_154.setObjectName(u"frame_154")
        self.frame_154.setFrameShape(QFrame.StyledPanel)
        self.frame_154.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_450 = QHBoxLayout(self.frame_154)
        self.horizontalLayout_450.setSpacing(0)
        self.horizontalLayout_450.setObjectName(u"horizontalLayout_450")
        self.horizontalLayout_450.setContentsMargins(0, 0, 0, 0)
        self.label_104 = QLabel(self.frame_154)
        self.label_104.setObjectName(u"label_104")
        self.label_104.setStyleSheet(u"color:  rgb(126, 34, 206);\n"
"font-weight : bold;\n"
"font-size: 16px;")
        self.label_104.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_450.addWidget(self.label_104)


        self.horizontalLayout_449.addWidget(self.frame_154)


        self.verticalLayout_119.addWidget(self.widget_312)


        self.horizontalLayout_446.addWidget(self.widget_310)


        self.horizontalLayout_445.addWidget(self.widget_309)

        self.scrollArea_13.setWidget(self.scrollAreaWidgetContents_13)

        self.horizontalLayout_444.addWidget(self.scrollArea_13)


        self.verticalLayout_118.addWidget(self.widget_308)


        self.verticalLayout_117.addWidget(self.widget_302)


        self.horizontalLayout_451.addWidget(self.widget_298)

        self.stackedWidget_7.addWidget(self.RealTimeScanThreatsPage)

        self.verticalLayout_103.addWidget(self.stackedWidget_7)


        self.verticalLayout_102.addWidget(self.widget_232)


        self.horizontalLayout_245.addWidget(self.alertsAndNotificationWhite)


        self.verticalLayout_68.addWidget(self.widget_165)


        self.horizontalLayout_242.addWidget(self.widget_163)


        self.horizontalLayout_241.addWidget(self.centerContent8, 0, Qt.AlignTop)


        self.horizontalLayout_251.addWidget(self.alertsNNotificationSubContainer)

        self.scrollArea_8.setWidget(self.scrollAreaWidgetContents_8)

        self.horizontalLayout_240.addWidget(self.scrollArea_8)

        self.stackedWidget.addWidget(self.alertsNNotification)

        self.horizontalLayout_25.addWidget(self.stackedWidget)


        self.horizontalLayout_11.addWidget(self.mainContent)


        self.verticalLayout.addWidget(self.mainBody)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(7)
        self.stackedWidget_2.setCurrentIndex(0)
        self.stackedWidget_3.setCurrentIndex(0)
        self.stackedWidget_4.setCurrentIndex(0)
        self.stackedWidget_5.setCurrentIndex(0)
        self.stackedWidget_6.setCurrentIndex(0)
        self.stackedWidget_7.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.logo.setText("")
        self.name.setText(QCoreApplication.translate("MainWindow", u"MidBrain", None))
        self.minimizeBtn.setText("")
        self.maximizeBtn.setText("")
        self.closeBtn.setText("")
        self.menuBtn.setText(QCoreApplication.translate("MainWindow", u"Menu", None))
        self.HomeBtn.setText(QCoreApplication.translate("MainWindow", u"Home", None))
        self.ScanSystemBtn.setText(QCoreApplication.translate("MainWindow", u"Scan Full System", None))
        self.ScanDirectoryBtn.setText(QCoreApplication.translate("MainWindow", u"Scan Any Directory", None))
        self.ScanFileBtn.setText(QCoreApplication.translate("MainWindow", u"Scan Any File", None))
        self.JunkFileBtn.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.RamBoostBtn.setText(QCoreApplication.translate("MainWindow", u"Ram Booster", None))
        self.RealTimeBtn.setText(QCoreApplication.translate("MainWindow", u"Real Time Protection", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Alert and Notifications", None))
        self.SettingsBtn.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.label.setText("")
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Good to see you", None))
        self.alertsNNotifications.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications", None))
        self.MidBrain.setText(QCoreApplication.translate("MainWindow", u"MidBrain", None))
        self.description.setText(QCoreApplication.translate("MainWindow", u"\"MidBrain Antivirus: Smart Protection, Seamless Security\"", None))
        self.AboutUs.setText(QCoreApplication.translate("MainWindow", u"About Us", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Real-Time Protection", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Enable/Disable Real- Time Protection", None))
        self.label_8.setText("")
        self.RealTimeBtn1.setText(QCoreApplication.translate("MainWindow", u"Change setting for Real-Time Protection", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Scan Particular Directory", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Scan your particular directory / folder", None))
        self.label_4.setText("")
        self.ScanDirectoryBtn1.setText(QCoreApplication.translate("MainWindow", u"Go for Directory Scan", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Ram Booster", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Boost your Ram", None))
        self.label_7.setText("")
        self.RamBoostBtn1.setText(QCoreApplication.translate("MainWindow", u"Go for Ram Booster", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Scan Full System", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Scan your full computer system", None))
        self.label_3.setText("")
        self.ScanSystemBtn1.setText(QCoreApplication.translate("MainWindow", u"Go for Full System Scan", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Remove all Junk Files in your system", None))
        self.label_6.setText("")
        self.JunkFileBtn1.setText(QCoreApplication.translate("MainWindow", u"Go for Junk File Remover", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Scan Particular File", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Scan your particular file", None))
        self.label_5.setText("")
        self.ScanFileBtn1.setText(QCoreApplication.translate("MainWindow", u"Go for File Scan", None))
        self.percent1.setText(QCoreApplication.translate("MainWindow", u"0%", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Total Files in System", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"Total Scanned Files", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"Total Threats Found", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.pauseScan1.setText(QCoreApplication.translate("MainWindow", u"Pause Scan", None))
        self.endScan1.setText(QCoreApplication.translate("MainWindow", u"End Scan", None))
        self.label_60.setText("")
        self.EveryThingLooksGoodLabel1.setText(QCoreApplication.translate("MainWindow", u"Everything looks good", None))
        self.label_62.setText(QCoreApplication.translate("MainWindow", u"0 Threats Found", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"RAM Booster", None))
        self.label_61.setText("")
        self.DangerLabel1.setText(QCoreApplication.translate("MainWindow", u"Danger", None))
        self.label_64.setText(QCoreApplication.translate("MainWindow", u"Threats Found", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Delete All Threats", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"View All Threats", None))
        self.pageHeading1.setText(QCoreApplication.translate("MainWindow", u"Full System Scan", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Scan your full system including all the folders and files. Note that, it may take longer time in order to scan your full system. So do not quit the MidBrain Antivirus or do not shut down your computer.", None))
        self.scanPage1.setText(QCoreApplication.translate("MainWindow", u"Scan Full System", None))
        self.percent2.setText(QCoreApplication.translate("MainWindow", u"0%", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Total Files in given Directory", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"Total Scanned Files", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"Total Threats Found", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.pauseScan2.setText(QCoreApplication.translate("MainWindow", u"Pause Scan", None))
        self.endScan2.setText(QCoreApplication.translate("MainWindow", u"End Scan", None))
        self.label_63.setText("")
        self.EveryThingLooksGoodLabel2.setText(QCoreApplication.translate("MainWindow", u"Everything looks good", None))
        self.label_65.setText(QCoreApplication.translate("MainWindow", u"0 Threats Found", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"RAM Booster", None))
        self.label_66.setText("")
        self.DangerLabel2.setText(QCoreApplication.translate("MainWindow", u"Danger", None))
        self.label_67.setText(QCoreApplication.translate("MainWindow", u"Threats Found", None))
        self.pushButton_8.setText(QCoreApplication.translate("MainWindow", u"Delete All Threats", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"View All Threats", None))
        self.pageHeading2.setText(QCoreApplication.translate("MainWindow", u"Directory Scan", None))
        self.label_34.setText(QCoreApplication.translate("MainWindow", u"Scan your particular directory or folder in your system. It will scan all the folders and files present in given directory path. If the given directory contain more files, then it may take longer files in order to scan the directory", None))
        self.scanPage2.setText(QCoreApplication.translate("MainWindow", u"Scan Directory", None))
        self.label_59.setText(QCoreApplication.translate("MainWindow", u"Selected Directory: c://aditya", None))
        self.percent3.setText(QCoreApplication.translate("MainWindow", u"0%", None))
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"Total Files in given Directory", None))
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"Total Scanned Files", None))
        self.label_37.setText(QCoreApplication.translate("MainWindow", u"Total Threats Found", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_39.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.pauseScan3.setText(QCoreApplication.translate("MainWindow", u"Pause Scan", None))
        self.endScan3.setText(QCoreApplication.translate("MainWindow", u"End Scan", None))
        self.label_68.setText("")
        self.EveryThingLooksGoodLabel3.setText(QCoreApplication.translate("MainWindow", u"Everything looks good", None))
        self.label_69.setText(QCoreApplication.translate("MainWindow", u"0 Threats Found", None))
        self.pushButton_10.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.pushButton_11.setText(QCoreApplication.translate("MainWindow", u"RAM Booster", None))
        self.label_70.setText("")
        self.DangerLabel3.setText(QCoreApplication.translate("MainWindow", u"Danger", None))
        self.label_71.setText(QCoreApplication.translate("MainWindow", u"Threats Found", None))
        self.pushButton_12.setText(QCoreApplication.translate("MainWindow", u"Delete All Threats", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"View All Threats", None))
        self.pageHeading3.setText(QCoreApplication.translate("MainWindow", u"File Scan", None))
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"Scan your particular file with File Scan feature.", None))
        self.scanPage3.setText(QCoreApplication.translate("MainWindow", u"Scan File", None))
        self.percent4.setText(QCoreApplication.translate("MainWindow", u"0%", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"Total Junk Files", None))
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"Total Size of Junk Files", None))
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"Total Junk File Removed", None))
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_46.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.pauseScan4.setText(QCoreApplication.translate("MainWindow", u"Clean Up all Junk Files", None))
        self.label_72.setText("")
        self.SuccessLabel4.setText(QCoreApplication.translate("MainWindow", u"Junk Files Removed Successfully", None))
        self.pushButton_14.setText(QCoreApplication.translate("MainWindow", u"Full System Scan", None))
        self.pushButton_15.setText(QCoreApplication.translate("MainWindow", u"RAM Booster", None))
        self.pageHeading4.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.label_48.setText(QCoreApplication.translate("MainWindow", u"Remove all Junk File that are unwanted files from your system. These Junk Files takes unnecessary memory of your system which slow down your system.", None))
        self.fetchJunkFilesBtn.setText(QCoreApplication.translate("MainWindow", u"Fetch all Junk Files", None))
        self.label_49.setText(QCoreApplication.translate("MainWindow", u"Note: Some Junk Files may be not removed", None))
        self.percent5.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_50.setText(QCoreApplication.translate("MainWindow", u"Total Cache", None))
        self.label_51.setText(QCoreApplication.translate("MainWindow", u"Total Applications Opened", None))
        self.label_53.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_54.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.pauseScan5.setText(QCoreApplication.translate("MainWindow", u"Boost Ram", None))
        self.back5.setText("")
        self.label_73.setText("")
        self.SuccessLabel5.setText(QCoreApplication.translate("MainWindow", u"You RAM has been Boosted", None))
        self.label_75.setText(QCoreApplication.translate("MainWindow", u"Total Available RAM : ", None))
        self.pushButton_16.setText(QCoreApplication.translate("MainWindow", u"Full System Scan", None))
        self.pushButton_17.setText(QCoreApplication.translate("MainWindow", u"Junk File Remover", None))
        self.pageHeading5.setText(QCoreApplication.translate("MainWindow", u"Ram Booster", None))
        self.label_56.setText(QCoreApplication.translate("MainWindow", u"Boost your Ram with Ram Booster. It clears your ram, and boost the speed of your system.", None))
        self.label_57.setText("")
        self.pageHeading6.setText(QCoreApplication.translate("MainWindow", u"Real Time Protection", None))
        self.label_58.setText(QCoreApplication.translate("MainWindow", u"Real Time protection enables to keep an eye on your system each and every second. This feature will detect any threat in your system as it gets entered in your system", None))
        self.label_52.setText(QCoreApplication.translate("MainWindow", u"Make On / Off", None))
        self.realTimeBtn.setText(QCoreApplication.translate("MainWindow", u"Make it On", None))
        self.label_55.setText(QCoreApplication.translate("MainWindow", u"Real Time Protection is currenly Off", None))
        self.warning4.setText(QCoreApplication.translate("MainWindow", u"Note: If you On the Real Time Protection feature, then it may use more system resource like CPU, or RAM. So ensure you have suffiencient powerfull PC. If your system gets hang, then please turn of this feature", None))
        self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications", None))
        self.pushButton_18.setText(QCoreApplication.translate("MainWindow", u"All Threats \u25bc", None))
        self.pushButton_19.setText(QCoreApplication.translate("MainWindow", u"Full System Scan Threats \u25bc", None))
        self.pushButton_20.setText(QCoreApplication.translate("MainWindow", u"Directory Scan Threats \u25bc", None))
        self.pushButton_21.setText(QCoreApplication.translate("MainWindow", u"File Scan Threats \u25bc", None))
        self.pushButton_22.setText(QCoreApplication.translate("MainWindow", u"Real Time Scan Threats \u25bc", None))
        self.pushButton_23.setText(QCoreApplication.translate("MainWindow", u"Select All Threats", None))
        self.pushButton_24.setText(QCoreApplication.translate("MainWindow", u"Delete All Selected Threats", None))
        self.label_74.setText(QCoreApplication.translate("MainWindow", u"Select/Deselect", None))
        self.label_76.setText(QCoreApplication.translate("MainWindow", u"Threat Path", None))
        self.label_77.setText(QCoreApplication.translate("MainWindow", u"Threat Infomation", None))
        self.label_78.setText(QCoreApplication.translate("MainWindow", u"Scan Type", None))
        self.label_79.setText("")
        self.label_80.setText(QCoreApplication.translate("MainWindow", u"There are no Threats", None))
        self.pushButton_25.setText(QCoreApplication.translate("MainWindow", u"Select All Threats", None))
        self.pushButton_26.setText(QCoreApplication.translate("MainWindow", u"Delete All Selected Threats", None))
        self.label_81.setText(QCoreApplication.translate("MainWindow", u"Select/Deselect", None))
        self.label_82.setText(QCoreApplication.translate("MainWindow", u"Threat Path", None))
        self.label_83.setText(QCoreApplication.translate("MainWindow", u"Threat Infomation", None))
        self.label_84.setText(QCoreApplication.translate("MainWindow", u"Scan Type", None))
        self.label_85.setText("")
        self.label_86.setText(QCoreApplication.translate("MainWindow", u"There are no Threats found in Full System Scan", None))
        self.pushButton_27.setText(QCoreApplication.translate("MainWindow", u"Select All Threats", None))
        self.pushButton_28.setText(QCoreApplication.translate("MainWindow", u"Delete All Selected Threats", None))
        self.label_87.setText(QCoreApplication.translate("MainWindow", u"Select/Deselect", None))
        self.label_88.setText(QCoreApplication.translate("MainWindow", u"Threat Path", None))
        self.label_89.setText(QCoreApplication.translate("MainWindow", u"Threat Infomation", None))
        self.label_90.setText(QCoreApplication.translate("MainWindow", u"Scan Type", None))
        self.label_91.setText("")
        self.label_92.setText(QCoreApplication.translate("MainWindow", u"There are no Threats found in Directory Scan", None))
        self.pushButton_29.setText(QCoreApplication.translate("MainWindow", u"Select All Threats", None))
        self.pushButton_30.setText(QCoreApplication.translate("MainWindow", u"Delete All Selected Threats", None))
        self.label_93.setText(QCoreApplication.translate("MainWindow", u"Select/Deselect", None))
        self.label_94.setText(QCoreApplication.translate("MainWindow", u"Threat Path", None))
        self.label_95.setText(QCoreApplication.translate("MainWindow", u"Threat Infomation", None))
        self.label_96.setText(QCoreApplication.translate("MainWindow", u"Scan Type", None))
        self.label_97.setText("")
        self.label_98.setText(QCoreApplication.translate("MainWindow", u"There are no Threats found in File Scan", None))
        self.pushButton_31.setText(QCoreApplication.translate("MainWindow", u"Select All Threats", None))
        self.pushButton_32.setText(QCoreApplication.translate("MainWindow", u"Delete All Selected Threats", None))
        self.label_99.setText(QCoreApplication.translate("MainWindow", u"Select/Deselect", None))
        self.label_100.setText(QCoreApplication.translate("MainWindow", u"Threat Path", None))
        self.label_101.setText(QCoreApplication.translate("MainWindow", u"Threat Infomation", None))
        self.label_102.setText(QCoreApplication.translate("MainWindow", u"Scan Type", None))
        self.label_103.setText("")
        self.label_104.setText(QCoreApplication.translate("MainWindow", u"There are no Threats found in Real Time Scan", None))
    # retranslateUi

