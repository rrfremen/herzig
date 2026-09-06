# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'streamer.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_widget_streamer(object):
    def setupUi(self, widget_streamer):
        if not widget_streamer.objectName():
            widget_streamer.setObjectName(u"widget_streamer")
        widget_streamer.resize(756, 504)
        self.gridLayout = QGridLayout(widget_streamer)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout_streamer = QVBoxLayout()
        self.verticalLayout_streamer.setSpacing(0)
        self.verticalLayout_streamer.setObjectName(u"verticalLayout_streamer")
        self.horizontalLayout_plotter = QHBoxLayout()
        self.horizontalLayout_plotter.setObjectName(u"horizontalLayout_plotter")
        self.widget = QWidget(widget_streamer)
        self.widget.setObjectName(u"widget")

        self.horizontalLayout_plotter.addWidget(self.widget)

        self.verticalLayout_side = QVBoxLayout()
        self.verticalLayout_side.setObjectName(u"verticalLayout_side")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_side.addItem(self.verticalSpacer)

        self.label_bpm = QLabel(widget_streamer)
        self.label_bpm.setObjectName(u"label_bpm")

        self.verticalLayout_side.addWidget(self.label_bpm)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_side.addItem(self.verticalSpacer_2)

        self.label_status = QLabel(widget_streamer)
        self.label_status.setObjectName(u"label_status")

        self.verticalLayout_side.addWidget(self.label_status)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_side.addItem(self.verticalSpacer_3)


        self.horizontalLayout_plotter.addLayout(self.verticalLayout_side)

        self.horizontalLayout_plotter.setStretch(0, 4)
        self.horizontalLayout_plotter.setStretch(1, 1)

        self.verticalLayout_streamer.addLayout(self.horizontalLayout_plotter)

        self.horizontalLayout_controller = QHBoxLayout()
        self.horizontalLayout_controller.setObjectName(u"horizontalLayout_controller")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_inputSelector = QHBoxLayout()
        self.horizontalLayout_inputSelector.setObjectName(u"horizontalLayout_inputSelector")
        self.label_input = QLabel(widget_streamer)
        self.label_input.setObjectName(u"label_input")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_input.sizePolicy().hasHeightForWidth())
        self.label_input.setSizePolicy(sizePolicy)

        self.horizontalLayout_inputSelector.addWidget(self.label_input)

        self.pushButton_input = QPushButton(widget_streamer)
        self.pushButton_input.setObjectName(u"pushButton_input")

        self.horizontalLayout_inputSelector.addWidget(self.pushButton_input)

        self.horizontalLayout_inputSelector.setStretch(0, 2)
        self.horizontalLayout_inputSelector.setStretch(1, 1)

        self.verticalLayout.addLayout(self.horizontalLayout_inputSelector)

        self.horizontalLayout_modelSelector = QHBoxLayout()
        self.horizontalLayout_modelSelector.setObjectName(u"horizontalLayout_modelSelector")
        self.label_model = QLabel(widget_streamer)
        self.label_model.setObjectName(u"label_model")
        sizePolicy.setHeightForWidth(self.label_model.sizePolicy().hasHeightForWidth())
        self.label_model.setSizePolicy(sizePolicy)

        self.horizontalLayout_modelSelector.addWidget(self.label_model)

        self.pushButton_model = QPushButton(widget_streamer)
        self.pushButton_model.setObjectName(u"pushButton_model")

        self.horizontalLayout_modelSelector.addWidget(self.pushButton_model)

        self.horizontalLayout_modelSelector.setStretch(0, 2)
        self.horizontalLayout_modelSelector.setStretch(1, 1)

        self.verticalLayout.addLayout(self.horizontalLayout_modelSelector)


        self.horizontalLayout_controller.addLayout(self.verticalLayout)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_controller.addItem(self.horizontalSpacer)

        self.pushButton_startStop = QPushButton(widget_streamer)
        self.pushButton_startStop.setObjectName(u"pushButton_startStop")

        self.horizontalLayout_controller.addWidget(self.pushButton_startStop)

        self.pushButton_settings = QPushButton(widget_streamer)
        self.pushButton_settings.setObjectName(u"pushButton_settings")

        self.horizontalLayout_controller.addWidget(self.pushButton_settings)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_controller.addItem(self.horizontalSpacer_2)

        self.horizontalLayout_controller.setStretch(0, 4)
        self.horizontalLayout_controller.setStretch(1, 2)
        self.horizontalLayout_controller.setStretch(2, 1)
        self.horizontalLayout_controller.setStretch(3, 1)
        self.horizontalLayout_controller.setStretch(4, 2)

        self.verticalLayout_streamer.addLayout(self.horizontalLayout_controller)

        self.verticalLayout_streamer.setStretch(0, 5)
        self.verticalLayout_streamer.setStretch(1, 1)

        self.gridLayout.addLayout(self.verticalLayout_streamer, 0, 0, 1, 1)


        self.retranslateUi(widget_streamer)

        QMetaObject.connectSlotsByName(widget_streamer)
    # setupUi

    def retranslateUi(self, widget_streamer):
        widget_streamer.setWindowTitle(QCoreApplication.translate("widget_streamer", u"Form", None))
        self.label_bpm.setText(QCoreApplication.translate("widget_streamer", u"BPM", None))
        self.label_status.setText(QCoreApplication.translate("widget_streamer", u"Status", None))
        self.label_input.setText("")
        self.pushButton_input.setText(QCoreApplication.translate("widget_streamer", u"Select Input", None))
        self.label_model.setText("")
        self.pushButton_model.setText(QCoreApplication.translate("widget_streamer", u"Select Model", None))
        self.pushButton_startStop.setText(QCoreApplication.translate("widget_streamer", u"Start", None))
        self.pushButton_settings.setText(QCoreApplication.translate("widget_streamer", u"Settings", None))
    # retranslateUi

