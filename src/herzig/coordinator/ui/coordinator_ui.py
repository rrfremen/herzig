# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coordinator.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QMainWindow,
    QMenuBar, QSizePolicy, QStackedWidget, QStatusBar,
    QWidget)

class Ui_coordinator(object):
    def setupUi(self, coordinator):
        if not coordinator.objectName():
            coordinator.setObjectName(u"coordinator")
        coordinator.resize(800, 600)
        coordinator.setMinimumSize(QSize(800, 600))
        self.widget_central = QWidget(coordinator)
        self.widget_central.setObjectName(u"widget_central")
        self.widget_central.setMinimumSize(QSize(0, 0))
        self.gridLayout_2 = QGridLayout(self.widget_central)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.layout_central = QHBoxLayout()
        self.layout_central.setObjectName(u"layout_central")
        self.stacked_widget_central = QStackedWidget(self.widget_central)
        self.stacked_widget_central.setObjectName(u"stacked_widget_central")

        self.layout_central.addWidget(self.stacked_widget_central)


        self.gridLayout_2.addLayout(self.layout_central, 0, 0, 1, 1)

        coordinator.setCentralWidget(self.widget_central)
        self.menubar = QMenuBar(coordinator)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 30))
        coordinator.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(coordinator)
        self.statusbar.setObjectName(u"statusbar")
        coordinator.setStatusBar(self.statusbar)

        self.retranslateUi(coordinator)

        self.stacked_widget_central.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(coordinator)
    # setupUi

    def retranslateUi(self, coordinator):
        coordinator.setWindowTitle("")
    # retranslateUi

