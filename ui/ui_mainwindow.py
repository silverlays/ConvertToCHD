# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenu, QMenuBar,
    QPushButton, QRadioButton, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)
import rc_app

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(647, 372)
        self.configure_action = QAction(MainWindow)
        self.configure_action.setObjectName(u"configure_action")
        self.about_qt_action = QAction(MainWindow)
        self.about_qt_action.setObjectName(u"about_qt_action")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.warning_label = QLabel(self.centralwidget)
        self.warning_label.setObjectName(u"warning_label")
        self.warning_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.warning_label)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.groupBox.sizePolicy().hasHeightForWidth())
        self.groupBox.setSizePolicy(sizePolicy)
        self.horizontalLayout = QHBoxLayout(self.groupBox)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.input_label = QLabel(self.groupBox)
        self.input_label.setObjectName(u"input_label")

        self.horizontalLayout.addWidget(self.input_label)

        self.input_le = QLineEdit(self.groupBox)
        self.input_le.setObjectName(u"input_le")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.input_le.sizePolicy().hasHeightForWidth())
        self.input_le.setSizePolicy(sizePolicy1)

        self.horizontalLayout.addWidget(self.input_le)

        self.input_pb = QPushButton(self.groupBox)
        self.input_pb.setObjectName(u"input_pb")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.input_pb.sizePolicy().hasHeightForWidth())
        self.input_pb.setSizePolicy(sizePolicy2)
        self.input_pb.setMaximumSize(QSize(30, 16777215))
        self.input_pb.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.input_pb)


        self.verticalLayout.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        sizePolicy.setHeightForWidth(self.groupBox_2.sizePolicy().hasHeightForWidth())
        self.groupBox_2.setSizePolicy(sizePolicy)
        self.horizontalLayout_2 = QHBoxLayout(self.groupBox_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.output_label = QLabel(self.groupBox_2)
        self.output_label.setObjectName(u"output_label")

        self.horizontalLayout_2.addWidget(self.output_label)

        self.output_le = QLineEdit(self.groupBox_2)
        self.output_le.setObjectName(u"output_le")
        sizePolicy1.setHeightForWidth(self.output_le.sizePolicy().hasHeightForWidth())
        self.output_le.setSizePolicy(sizePolicy1)

        self.horizontalLayout_2.addWidget(self.output_le)

        self.output_pb = QPushButton(self.groupBox_2)
        self.output_pb.setObjectName(u"output_pb")
        sizePolicy2.setHeightForWidth(self.output_pb.sizePolicy().hasHeightForWidth())
        self.output_pb.setSizePolicy(sizePolicy2)
        self.output_pb.setMaximumSize(QSize(30, 16777215))
        self.output_pb.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_2.addWidget(self.output_pb)


        self.verticalLayout.addWidget(self.groupBox_2)

        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName(u"groupBox_3")
        sizePolicy.setHeightForWidth(self.groupBox_3.sizePolicy().hasHeightForWidth())
        self.groupBox_3.setSizePolicy(sizePolicy)
        self.groupBox_3.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.groupBox_3.setFlat(False)
        self.horizontalLayout_3 = QHBoxLayout(self.groupBox_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.create_cd_rb = QRadioButton(self.groupBox_3)
        self.create_cd_rb.setObjectName(u"create_cd_rb")

        self.horizontalLayout_3.addWidget(self.create_cd_rb)

        self.create_dvd_rb = QRadioButton(self.groupBox_3)
        self.create_dvd_rb.setObjectName(u"create_dvd_rb")

        self.horizontalLayout_3.addWidget(self.create_dvd_rb)

        self.extract_cd_rb = QRadioButton(self.groupBox_3)
        self.extract_cd_rb.setObjectName(u"extract_cd_rb")

        self.horizontalLayout_3.addWidget(self.extract_cd_rb)

        self.extract_dvd_rb = QRadioButton(self.groupBox_3)
        self.extract_dvd_rb.setObjectName(u"extract_dvd_rb")

        self.horizontalLayout_3.addWidget(self.extract_dvd_rb)


        self.verticalLayout.addWidget(self.groupBox_3)

        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_4 = QHBoxLayout(self.widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.launch_pb = QPushButton(self.widget)
        self.launch_pb.setObjectName(u"launch_pb")
        self.launch_pb.setEnabled(False)
        font = QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.launch_pb.setFont(font)
        self.launch_pb.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.launch_pb)

        self.exit_pb = QPushButton(self.widget)
        self.exit_pb.setObjectName(u"exit_pb")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.exit_pb.sizePolicy().hasHeightForWidth())
        self.exit_pb.setSizePolicy(sizePolicy3)

        self.horizontalLayout_4.addWidget(self.exit_pb)


        self.verticalLayout.addWidget(self.widget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 647, 33))
        self.menuOptions = QMenu(self.menubar)
        self.menuOptions.setObjectName(u"menuOptions")
        self.menuAbout = QMenu(self.menubar)
        self.menuAbout.setObjectName(u"menuAbout")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        self.statusbar.setSizeGripEnabled(False)
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuOptions.menuAction())
        self.menubar.addAction(self.menuAbout.menuAction())
        self.menuOptions.addAction(self.configure_action)
        self.menuAbout.addAction(self.about_qt_action)

        self.retranslateUi(MainWindow)

        self.launch_pb.setDefault(True)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"ConvertToCHD", None))
        self.configure_action.setText(QCoreApplication.translate("MainWindow", u"Configure...", None))
        self.about_qt_action.setText(QCoreApplication.translate("MainWindow", u"About Qt...", None))
        self.warning_label.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:11pt; font-weight:700; color:#cc0000;\">WARNING: CHDMan DOESN'T accept latin1 character !!!<br/>(just switch your Windows to UTF-8)</span></p></body></html>", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Input", None))
        self.input_label.setText(QCoreApplication.translate("MainWindow", u"Path:", None))
        self.input_pb.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Output", None))
        self.output_label.setText(QCoreApplication.translate("MainWindow", u"Path:", None))
        self.output_pb.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Operation", None))
        self.create_cd_rb.setText(QCoreApplication.translate("MainWindow", u"Create CD", None))
        self.create_cd_rb.setProperty(u"operation", QCoreApplication.translate("MainWindow", u"createcd", None))
        self.create_dvd_rb.setText(QCoreApplication.translate("MainWindow", u"Create DVD", None))
        self.create_dvd_rb.setProperty(u"operation", QCoreApplication.translate("MainWindow", u"createdvd", None))
        self.extract_cd_rb.setText(QCoreApplication.translate("MainWindow", u"Extract CD", None))
        self.extract_cd_rb.setProperty(u"operation", QCoreApplication.translate("MainWindow", u"extractcd", None))
        self.extract_dvd_rb.setText(QCoreApplication.translate("MainWindow", u"Extract DVD", None))
        self.extract_dvd_rb.setProperty(u"operation", QCoreApplication.translate("MainWindow", u"extractdvd", None))
        self.launch_pb.setText(QCoreApplication.translate("MainWindow", u"Launch", None))
        self.exit_pb.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.menuOptions.setTitle(QCoreApplication.translate("MainWindow", u"Options", None))
        self.menuAbout.setTitle(QCoreApplication.translate("MainWindow", u"About", None))
    # retranslateUi

