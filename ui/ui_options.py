# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'options.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QCheckBox, QDialog,
    QDialogButtonBox, QGroupBox, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_OptionsDialog(object):
    def setupUi(self, OptionsDialog):
        if not OptionsDialog.objectName():
            OptionsDialog.setObjectName(u"OptionsDialog")
        OptionsDialog.resize(552, 280)
        self.verticalLayout_3 = QVBoxLayout(OptionsDialog)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.groupBox = QGroupBox(OptionsDialog)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout = QVBoxLayout(self.groupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.chdman_cb = QCheckBox(self.groupBox)
        self.chdman_cb.setObjectName(u"chdman_cb")
        self.chdman_cb.setChecked(True)

        self.verticalLayout.addWidget(self.chdman_cb)

        self.chdman_widget = QWidget(self.groupBox)
        self.chdman_widget.setObjectName(u"chdman_widget")
        self.chdman_widget.setEnabled(False)
        self.horizontalLayout_3 = QHBoxLayout(self.chdman_widget)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.chdman_label = QLabel(self.chdman_widget)
        self.chdman_label.setObjectName(u"chdman_label")

        self.horizontalLayout_3.addWidget(self.chdman_label)

        self.chdman_le = QLineEdit(self.chdman_widget)
        self.chdman_le.setObjectName(u"chdman_le")

        self.horizontalLayout_3.addWidget(self.chdman_le)

        self.chdman_pb = QPushButton(self.chdman_widget)
        self.chdman_pb.setObjectName(u"chdman_pb")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.chdman_pb.sizePolicy().hasHeightForWidth())
        self.chdman_pb.setSizePolicy(sizePolicy)
        self.chdman_pb.setMaximumSize(QSize(30, 16777215))
        self.chdman_pb.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_3.addWidget(self.chdman_pb)


        self.verticalLayout.addWidget(self.chdman_widget)


        self.verticalLayout_3.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(OptionsDialog)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.output_path_cb = QCheckBox(self.groupBox_2)
        self.output_path_cb.setObjectName(u"output_path_cb")
        self.output_path_cb.setChecked(True)

        self.verticalLayout_2.addWidget(self.output_path_cb)

        self.output_path_widget = QWidget(self.groupBox_2)
        self.output_path_widget.setObjectName(u"output_path_widget")
        self.output_path_widget.setEnabled(False)
        self.horizontalLayout_4 = QHBoxLayout(self.output_path_widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.output_path_label = QLabel(self.output_path_widget)
        self.output_path_label.setObjectName(u"output_path_label")

        self.horizontalLayout_4.addWidget(self.output_path_label)

        self.output_path_le = QLineEdit(self.output_path_widget)
        self.output_path_le.setObjectName(u"output_path_le")

        self.horizontalLayout_4.addWidget(self.output_path_le)

        self.output_path_pb = QPushButton(self.output_path_widget)
        self.output_path_pb.setObjectName(u"output_path_pb")
        sizePolicy.setHeightForWidth(self.output_path_pb.sizePolicy().hasHeightForWidth())
        self.output_path_pb.setSizePolicy(sizePolicy)
        self.output_path_pb.setMaximumSize(QSize(30, 16777215))
        self.output_path_pb.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout_4.addWidget(self.output_path_pb)


        self.verticalLayout_2.addWidget(self.output_path_widget)


        self.verticalLayout_3.addWidget(self.groupBox_2)

        self.buttonBox = QDialogButtonBox(OptionsDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.verticalLayout_3.addWidget(self.buttonBox)


        self.retranslateUi(OptionsDialog)
        self.buttonBox.accepted.connect(OptionsDialog.accept)
        self.buttonBox.rejected.connect(OptionsDialog.reject)

        QMetaObject.connectSlotsByName(OptionsDialog)
    # setupUi

    def retranslateUi(self, OptionsDialog):
        OptionsDialog.setWindowTitle(QCoreApplication.translate("OptionsDialog", u"Options", None))
        self.groupBox.setTitle(QCoreApplication.translate("OptionsDialog", u"CHDMan", None))
        self.chdman_cb.setText(QCoreApplication.translate("OptionsDialog", u"Use internal CHDMan (0.283)", None))
        self.chdman_label.setText(QCoreApplication.translate("OptionsDialog", u"Path:", None))
        self.chdman_pb.setText(QCoreApplication.translate("OptionsDialog", u"...", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("OptionsDialog", u"Output folder", None))
        self.output_path_cb.setText(QCoreApplication.translate("OptionsDialog", u"Use same path as input", None))
        self.output_path_label.setText(QCoreApplication.translate("OptionsDialog", u"Path:", None))
        self.output_path_pb.setText(QCoreApplication.translate("OptionsDialog", u"...", None))
    # retranslateUi

