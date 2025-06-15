# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'passwordWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QStackedWidget, QVBoxLayout, QWidget)
import resources2_rc

class Ui_MainWindow2(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(938, 566)
        MainWindow.setStyleSheet(u"*{\n"
"	margin:0px;\n"
"	padding:0px;\n"
"	color:black;\n"
"	background-color: none;\n"
"	border: none;\n"
"}\n"
"\n"
"#centralwidget{\n"
"	background-color: #f4f4f6;\n"
"}\n"
"\n"
"#label_9{\n"
"	font-weight: bold;\n"
"}\n"
"#closeBtnContainer:hover{\n"
"	background-color:red;\n"
"}\n"
"\n"
"\n"
"#setMyPassword, #pushButton_2{\n"
"	border: 2px solid rgb(126, 34, 206);\n"
"	color: rgb(126, 34, 206);\n"
"	padding: 10px 15px;\n"
"	border-radius: 20px;\n"
"	font-weight:bold;\n"
"}\n"
"\n"
"#setMyPassword:hover, #pushButton_2:hover{\n"
"	background-color: rgb(126, 34, 206);\n"
"	color:white;\n"
"\n"
"}\n"
"\n"
"#lineEdit, #lineEdit_2{\n"
"	padding: 10px 10px;\n"
"	border-radius: 16px;\n"
"	background-color:white;\n"
"}\n"
"\n"
"\n"
"#label_3, #label_5{\n"
"	font-weight: bold;\n"
"	color: rgb(126, 34, 206);\n"
"	font-size: 20px;\n"
"}\n"
"\n"
"#warning, #label_7{\n"
"	font-size: 11px;\n"
"	color:#808080;\n"
"}\n"
"\n"
"#label_6{\n"
"	font-weight: bold;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"#widget_20{\n"
"	backgroun"
                        "d-color:white;\n"
"	border-radius:20px;\n"
"}\n"
"\n"
"#label_6{\n"
"	border: 2px solid black;\n"
"	border-radius: 20px;\n"
"	padding:0px 10px\n"
"}\n"
"\n"
"#label_6:hover{\n"
"	background-color: #f4f4f6;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.widget_2 = QWidget(self.widget)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout = QVBoxLayout(self.widget_2)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_3 = QWidget(self.widget_2)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMinimumSize(QSize(0, 35))
        self.widget_3.setMaximumSize(QSize(16777215, 35))
        self.horizontalLayout_3 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.widget_5 = QWidget(self.widget_3)
        self.widget_5.setObjectName(u"widget_5")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.widget_32 = QWidget(self.widget_5)
        self.widget_32.setObjectName(u"widget_32")
        self.horizontalLayout_40 = QHBoxLayout(self.widget_32)
        self.horizontalLayout_40.setSpacing(0)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.horizontalLayout_40.setContentsMargins(0, 0, 0, 0)
        self.widget_33 = QWidget(self.widget_32)
        self.widget_33.setObjectName(u"widget_33")
        self.horizontalLayout_41 = QHBoxLayout(self.widget_33)
        self.horizontalLayout_41.setSpacing(5)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.horizontalLayout_41.setContentsMargins(5, 0, 0, 0)
        self.frame_14 = QFrame(self.widget_33)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setFrameShape(QFrame.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_42 = QHBoxLayout(self.frame_14)
        self.horizontalLayout_42.setSpacing(0)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(0, 0, 0, 0)
        self.label_8 = QLabel(self.frame_14)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(25, 20))
        self.label_8.setMaximumSize(QSize(25, 20))
        self.label_8.setPixmap(QPixmap(u":/images/resources/images/Logo.png"))
        self.label_8.setScaledContents(True)

        self.horizontalLayout_42.addWidget(self.label_8)


        self.horizontalLayout_41.addWidget(self.frame_14)

        self.frame_15 = QFrame(self.widget_33)
        self.frame_15.setObjectName(u"frame_15")
        self.frame_15.setFrameShape(QFrame.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_43 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_43.setSpacing(0)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalLayout_43.setContentsMargins(0, 0, 0, 0)
        self.label_9 = QLabel(self.frame_15)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_43.addWidget(self.label_9)


        self.horizontalLayout_41.addWidget(self.frame_15)


        self.horizontalLayout_40.addWidget(self.widget_33, 0, Qt.AlignLeft)


        self.horizontalLayout_4.addWidget(self.widget_32)

        self.closeBtnContainer = QFrame(self.widget_5)
        self.closeBtnContainer.setObjectName(u"closeBtnContainer")
        self.closeBtnContainer.setFrameShape(QFrame.StyledPanel)
        self.closeBtnContainer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.closeBtnContainer)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.pushButton = QPushButton(self.closeBtnContainer)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(50, 0))
        self.pushButton.setMaximumSize(QSize(50, 16777215))
        icon = QIcon()
        icon.addFile(u":/feathers/resources/feather/x.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon)
        self.pushButton.setIconSize(QSize(40, 40))

        self.horizontalLayout_5.addWidget(self.pushButton)


        self.horizontalLayout_4.addWidget(self.closeBtnContainer, 0, Qt.AlignRight)


        self.horizontalLayout_3.addWidget(self.widget_5)


        self.verticalLayout.addWidget(self.widget_3)

        self.widget_4 = QWidget(self.widget_2)
        self.widget_4.setObjectName(u"widget_4")
        self.horizontalLayout_6 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(self.widget_4)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page_1 = QWidget()
        self.page_1.setObjectName(u"page_1")
        self.horizontalLayout_22 = QHBoxLayout(self.page_1)
        self.horizontalLayout_22.setSpacing(0)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.widget_6 = QWidget(self.page_1)
        self.widget_6.setObjectName(u"widget_6")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widget_6.sizePolicy().hasHeightForWidth())
        self.widget_6.setSizePolicy(sizePolicy)
        self.horizontalLayout_7 = QHBoxLayout(self.widget_6)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.widget_7 = QWidget(self.widget_6)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setMinimumSize(QSize(600, 0))
        self.widget_7.setMaximumSize(QSize(600, 16777215))
        self.horizontalLayout_8 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.widget_8 = QWidget(self.widget_7)
        self.widget_8.setObjectName(u"widget_8")
        self.verticalLayout_2 = QVBoxLayout(self.widget_8)
        self.verticalLayout_2.setSpacing(10)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 50)
        self.widget_9 = QWidget(self.widget_8)
        self.widget_9.setObjectName(u"widget_9")
        sizePolicy.setHeightForWidth(self.widget_9.sizePolicy().hasHeightForWidth())
        self.widget_9.setSizePolicy(sizePolicy)
        self.widget_9.setMinimumSize(QSize(0, 250))
        self.widget_9.setMaximumSize(QSize(16777215, 250))
        self.verticalLayout_3 = QVBoxLayout(self.widget_9)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.widget_11 = QWidget(self.widget_9)
        self.widget_11.setObjectName(u"widget_11")
        self.horizontalLayout_12 = QHBoxLayout(self.widget_11)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.widget_11)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_13.setSpacing(0)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.frame_3)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(150, 150))
        self.label.setMaximumSize(QSize(150, 150))
        self.label.setPixmap(QPixmap(u":/images/resources/images/password.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout_13.addWidget(self.label)


        self.horizontalLayout_12.addWidget(self.frame_3)


        self.verticalLayout_3.addWidget(self.widget_11)

        self.widget_12 = QWidget(self.widget_9)
        self.widget_12.setObjectName(u"widget_12")
        self.widget_12.setMinimumSize(QSize(0, 100))
        self.widget_12.setMaximumSize(QSize(16777215, 100))
        self.verticalLayout_4 = QVBoxLayout(self.widget_12)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.widget_13 = QWidget(self.widget_12)
        self.widget_13.setObjectName(u"widget_13")
        self.horizontalLayout_16 = QHBoxLayout(self.widget_13)
        self.horizontalLayout_16.setSpacing(0)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.frame_5 = QFrame(self.widget_13)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_17 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_17.setSpacing(0)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.frame_5)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_17.addWidget(self.label_3)


        self.horizontalLayout_16.addWidget(self.frame_5)


        self.verticalLayout_4.addWidget(self.widget_13)

        self.widget_14 = QWidget(self.widget_12)
        self.widget_14.setObjectName(u"widget_14")
        self.horizontalLayout_14 = QHBoxLayout(self.widget_14)
        self.horizontalLayout_14.setSpacing(0)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.frame_4 = QFrame(self.widget_14)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_15 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_15.setSpacing(0)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.frame_4)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_15.addWidget(self.label_2)


        self.horizontalLayout_14.addWidget(self.frame_4)


        self.verticalLayout_4.addWidget(self.widget_14)


        self.verticalLayout_3.addWidget(self.widget_12)


        self.verticalLayout_2.addWidget(self.widget_9)

        self.widget_10 = QWidget(self.widget_8)
        self.widget_10.setObjectName(u"widget_10")
        self.widget_10.setMinimumSize(QSize(0, 125))
        self.widget_10.setMaximumSize(QSize(16777215, 125))
        self.horizontalLayout_10 = QHBoxLayout(self.widget_10)
        self.horizontalLayout_10.setSpacing(0)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.widget_15 = QWidget(self.widget_10)
        self.widget_15.setObjectName(u"widget_15")
        self.widget_15.setMinimumSize(QSize(500, 0))
        self.widget_15.setMaximumSize(QSize(500, 16777215))
        self.verticalLayout_5 = QVBoxLayout(self.widget_15)
        self.verticalLayout_5.setSpacing(10)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.widget_16 = QWidget(self.widget_15)
        self.widget_16.setObjectName(u"widget_16")
        sizePolicy.setHeightForWidth(self.widget_16.sizePolicy().hasHeightForWidth())
        self.widget_16.setSizePolicy(sizePolicy)
        self.horizontalLayout_11 = QHBoxLayout(self.widget_16)
        self.horizontalLayout_11.setSpacing(0)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.frame_6 = QFrame(self.widget_16)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_20.setSpacing(0)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.lineEdit = QLineEdit(self.frame_6)
        self.lineEdit.setObjectName(u"lineEdit")

        self.horizontalLayout_20.addWidget(self.lineEdit)


        self.horizontalLayout_11.addWidget(self.frame_6)


        self.verticalLayout_5.addWidget(self.widget_16)

        self.widget_31 = QWidget(self.widget_15)
        self.widget_31.setObjectName(u"widget_31")
        self.horizontalLayout_38 = QHBoxLayout(self.widget_31)
        self.horizontalLayout_38.setSpacing(0)
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.horizontalLayout_38.setContentsMargins(0, 0, 0, 0)
        self.frame_13 = QFrame(self.widget_31)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setMinimumSize(QSize(0, 0))
        self.frame_13.setFrameShape(QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_39 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_39.setSpacing(0)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(0, 0, 0, 0)
        self.lineEdit_2 = QLineEdit(self.frame_13)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.horizontalLayout_39.addWidget(self.lineEdit_2)


        self.horizontalLayout_38.addWidget(self.frame_13)


        self.verticalLayout_5.addWidget(self.widget_31)

        self.widget_17 = QWidget(self.widget_15)
        self.widget_17.setObjectName(u"widget_17")
        self.widget_17.setMinimumSize(QSize(0, 25))
        self.widget_17.setMaximumSize(QSize(16777215, 25))
        self.horizontalLayout_18 = QHBoxLayout(self.widget_17)
        self.horizontalLayout_18.setSpacing(0)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.frame_2 = QFrame(self.widget_17)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_19.setSpacing(0)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.warning = QLabel(self.frame_2)
        self.warning.setObjectName(u"warning")
        self.warning.setMinimumSize(QSize(475, 0))
        self.warning.setMaximumSize(QSize(475, 16777215))
        self.warning.setWordWrap(True)

        self.horizontalLayout_19.addWidget(self.warning)


        self.horizontalLayout_18.addWidget(self.frame_2)


        self.verticalLayout_5.addWidget(self.widget_17)


        self.horizontalLayout_10.addWidget(self.widget_15)


        self.verticalLayout_2.addWidget(self.widget_10)

        self.widget_18 = QWidget(self.widget_8)
        self.widget_18.setObjectName(u"widget_18")
        self.widget_18.setMinimumSize(QSize(0, 50))
        self.widget_18.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout_9 = QHBoxLayout(self.widget_18)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.widget_18)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(200, 0))
        self.frame.setMaximumSize(QSize(200, 16777215))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_21 = QHBoxLayout(self.frame)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.setMyPassword = QPushButton(self.frame)
        self.setMyPassword.setObjectName(u"setMyPassword")
        self.setMyPassword.setMinimumSize(QSize(0, 0))
        self.setMyPassword.setMaximumSize(QSize(16777215, 16777215))
        self.setMyPassword.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_21.addWidget(self.setMyPassword)


        self.horizontalLayout_9.addWidget(self.frame)


        self.verticalLayout_2.addWidget(self.widget_18, 0, Qt.AlignBottom)


        self.horizontalLayout_8.addWidget(self.widget_8)


        self.horizontalLayout_7.addWidget(self.widget_7)


        self.horizontalLayout_22.addWidget(self.widget_6)

        self.stackedWidget.addWidget(self.page_1)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.horizontalLayout_23 = QHBoxLayout(self.page_2)
        self.horizontalLayout_23.setSpacing(0)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.widget_19 = QWidget(self.page_2)
        self.widget_19.setObjectName(u"widget_19")
        self.horizontalLayout_24 = QHBoxLayout(self.widget_19)
        self.horizontalLayout_24.setSpacing(0)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.widget_20 = QWidget(self.widget_19)
        self.widget_20.setObjectName(u"widget_20")
        self.widget_20.setMinimumSize(QSize(425, 500))
        self.widget_20.setMaximumSize(QSize(425, 500))
        self.verticalLayout_6 = QVBoxLayout(self.widget_20)
        self.verticalLayout_6.setSpacing(20)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(10, 10, 10, 10)
        self.widget_21 = QWidget(self.widget_20)
        self.widget_21.setObjectName(u"widget_21")
        self.horizontalLayout_25 = QHBoxLayout(self.widget_21)
        self.horizontalLayout_25.setSpacing(0)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(0, 0, 0, 0)
        self.frame_7 = QFrame(self.widget_21)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_26 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_26.setSpacing(0)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.label_4 = QLabel(self.frame_7)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(150, 150))
        self.label_4.setMaximumSize(QSize(150, 150))
        self.label_4.setPixmap(QPixmap(u":/images/resources/images/securityKey.png"))
        self.label_4.setScaledContents(True)

        self.horizontalLayout_26.addWidget(self.label_4)


        self.horizontalLayout_25.addWidget(self.frame_7)


        self.verticalLayout_6.addWidget(self.widget_21, 0, Qt.AlignTop)

        self.widget_22 = QWidget(self.widget_20)
        self.widget_22.setObjectName(u"widget_22")
        sizePolicy.setHeightForWidth(self.widget_22.sizePolicy().hasHeightForWidth())
        self.widget_22.setSizePolicy(sizePolicy)
        self.verticalLayout_7 = QVBoxLayout(self.widget_22)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.widget_23 = QWidget(self.widget_22)
        self.widget_23.setObjectName(u"widget_23")
        self.verticalLayout_8 = QVBoxLayout(self.widget_23)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(15, 0, 15, 0)
        self.widget_25 = QWidget(self.widget_23)
        self.widget_25.setObjectName(u"widget_25")
        self.horizontalLayout_27 = QHBoxLayout(self.widget_25)
        self.horizontalLayout_27.setSpacing(0)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.frame_8 = QFrame(self.widget_25)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_30 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_30.setSpacing(0)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.frame_8)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_30.addWidget(self.label_5)


        self.horizontalLayout_27.addWidget(self.frame_8)


        self.verticalLayout_8.addWidget(self.widget_25)

        self.widget_26 = QWidget(self.widget_23)
        self.widget_26.setObjectName(u"widget_26")
        self.widget_26.setMinimumSize(QSize(0, 40))
        self.widget_26.setMaximumSize(QSize(16777215, 40))
        self.horizontalLayout_28 = QHBoxLayout(self.widget_26)
        self.horizontalLayout_28.setSpacing(0)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.frame_9 = QFrame(self.widget_26)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_31 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_31.setSpacing(0)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.frame_9)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_31.addWidget(self.label_6)


        self.horizontalLayout_28.addWidget(self.frame_9)


        self.verticalLayout_8.addWidget(self.widget_26)

        self.widget_27 = QWidget(self.widget_23)
        self.widget_27.setObjectName(u"widget_27")
        self.horizontalLayout_29 = QHBoxLayout(self.widget_27)
        self.horizontalLayout_29.setSpacing(0)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.frame_10 = QFrame(self.widget_27)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setFrameShape(QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_32 = QHBoxLayout(self.frame_10)
        self.horizontalLayout_32.setSpacing(0)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.horizontalLayout_32.setContentsMargins(0, 0, 0, 0)
        self.label_7 = QLabel(self.frame_10)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setWordWrap(True)

        self.horizontalLayout_32.addWidget(self.label_7)


        self.horizontalLayout_29.addWidget(self.frame_10)


        self.verticalLayout_8.addWidget(self.widget_27)


        self.verticalLayout_7.addWidget(self.widget_23)

        self.widget_24 = QWidget(self.widget_22)
        self.widget_24.setObjectName(u"widget_24")
        self.horizontalLayout_33 = QHBoxLayout(self.widget_24)
        self.horizontalLayout_33.setSpacing(0)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.horizontalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.widget_28 = QWidget(self.widget_24)
        self.widget_28.setObjectName(u"widget_28")
        self.widget_28.setMinimumSize(QSize(0, 100))
        self.widget_28.setMaximumSize(QSize(16777215, 100))
        self.verticalLayout_9 = QVBoxLayout(self.widget_28)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.widget_29 = QWidget(self.widget_28)
        self.widget_29.setObjectName(u"widget_29")
        self.horizontalLayout_34 = QHBoxLayout(self.widget_29)
        self.horizontalLayout_34.setSpacing(0)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.frame_11 = QFrame(self.widget_29)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_36 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_36.setSpacing(0)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_36.setContentsMargins(15, 0, 0, 0)
        self.checkBox = QCheckBox(self.frame_11)
        self.checkBox.setObjectName(u"checkBox")
        self.checkBox.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_36.addWidget(self.checkBox)


        self.horizontalLayout_34.addWidget(self.frame_11)


        self.verticalLayout_9.addWidget(self.widget_29)

        self.widget_30 = QWidget(self.widget_28)
        self.widget_30.setObjectName(u"widget_30")
        self.horizontalLayout_35 = QHBoxLayout(self.widget_30)
        self.horizontalLayout_35.setSpacing(0)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.horizontalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.frame_12 = QFrame(self.widget_30)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_37 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_37.setSpacing(0)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.horizontalLayout_37.setContentsMargins(0, 0, 0, 0)
        self.pushButton_2 = QPushButton(self.frame_12)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_37.addWidget(self.pushButton_2)


        self.horizontalLayout_35.addWidget(self.frame_12)


        self.verticalLayout_9.addWidget(self.widget_30)


        self.horizontalLayout_33.addWidget(self.widget_28)


        self.verticalLayout_7.addWidget(self.widget_24)


        self.verticalLayout_6.addWidget(self.widget_22)


        self.horizontalLayout_24.addWidget(self.widget_20)


        self.horizontalLayout_23.addWidget(self.widget_19)

        self.stackedWidget.addWidget(self.page_2)

        self.horizontalLayout_6.addWidget(self.stackedWidget)


        self.verticalLayout.addWidget(self.widget_4)


        self.horizontalLayout_2.addWidget(self.widget_2)


        self.horizontalLayout.addWidget(self.widget)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_8.setText("")
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"MidBrain", None))
        self.pushButton.setText("")
        self.label.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Set the Password", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Set up a password to secure your antivirus settings and prevent unauthorized access.", None))
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter the password", None))
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Confirm the password", None))
        self.warning.setText(QCoreApplication.translate("MainWindow", u"Use at least 8 characters with an uppercase, a lowercase, a number, and a special character.", None))
        self.setMyPassword.setText(QCoreApplication.translate("MainWindow", u"Set My Password", None))
        self.label_4.setText("")
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Your Security Key", None))
#if QT_CONFIG(tooltip)
        self.label_6.setToolTip(QCoreApplication.translate("MainWindow", u"Copy this security key, and paste it at a safe place", None))
#endif // QT_CONFIG(tooltip)
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"A9d$3vG#kPqX7LmZrT2b", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Important: This is your security key. Keep it in a safe place! You will need it to reset your password if you forget it. If lost, recovery will not be possible.", None))
        self.checkBox.setText(QCoreApplication.translate("MainWindow", u"I have securely saved my security key.", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Open MidBrain Antivirus", None))
    # retranslateUi

