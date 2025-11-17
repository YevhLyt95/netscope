# -*- coding: utf-8 -*-
from PyQt6 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(750, 524)

        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setStyleSheet("background-color: rgb(170, 170, 170);")
        self.centralwidget.setObjectName("centralwidget")

        # === main layout ===
        self.mainLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.mainLayout.setContentsMargins(0, 0, 0, 0)
        self.mainLayout.setSpacing(0)

        # === left toolbar ===
        self.panelLeft = QtWidgets.QWidget(parent=self.centralwidget)
        self.panelLeft.setStyleSheet("""
            background-color: #f7f9fc;
            border-radius: 0 12px 12px 0;
            border: 1px solid #d0d0d0;
            padding: 12px;
        """)
        self.panelLeft.setObjectName("panelLeft")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.panelLeft)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")

        self.labelArray = QtWidgets.QLabel(parent=self.panelLeft)
        self.labelArray.setStyleSheet("background-color: rgba(25, 98, 255, 25); font-weight: bold; color: #333; margin-bottom: 4px;")
        self.labelArray.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelArray.setObjectName("labelArray")
        self.verticalLayout.addWidget(self.labelArray)

        self.comboArrays = QtWidgets.QComboBox(parent=self.panelLeft)
        self.comboArrays.setStyleSheet("padding: 4px; border: 1px solid #ccc; border-radius: 6px; background-color: #fff;")
        self.comboArrays.setObjectName("comboArrays")
        self.verticalLayout.addWidget(self.comboArrays)

        self.labelProjection = QtWidgets.QLabel(parent=self.panelLeft)
        self.labelProjection.setStyleSheet("background-color: rgba(25, 98, 255, 25); font-weight: bold; color: #333; margin-bottom: 4px;")
        self.labelProjection.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelProjection.setObjectName("labelProjection")
        self.verticalLayout.addWidget(self.labelProjection)

        self.comboProjection = QtWidgets.QComboBox(parent=self.panelLeft)
        self.comboProjection.setStyleSheet("padding: 4px; border: 1px solid #ccc; border-radius: 6px; background-color: #fff;")
        self.comboProjection.setObjectName("comboProjection")
        self.verticalLayout.addWidget(self.comboProjection)

        self.labelScale = QtWidgets.QLabel(parent=self.panelLeft)
        self.labelScale.setStyleSheet("background-color: rgba(25, 98, 255, 25); font-weight: bold; color: #333; margin-bottom: 4px;")
        self.labelScale.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.labelScale.setObjectName("labelScale")
        self.verticalLayout.addWidget(self.labelScale)

        self.spinScale = QtWidgets.QDoubleSpinBox(parent=self.panelLeft)
        self.spinScale.setStyleSheet("padding: 4px; border: 1px solid #ccc; border-radius: 6px; background-color: #fff; color: rgb(0, 0, 0);")
        self.spinScale.setMinimum(0.1)
        self.spinScale.setMaximum(10.0)
        self.spinScale.setSingleStep(0.1)
        self.spinScale.setProperty("value", 1.0)
        self.spinScale.setObjectName("spinScale")
        self.verticalLayout.addWidget(self.spinScale)

        self.labelInfo = QtWidgets.QLabel(parent=self.panelLeft)
        self.labelInfo.setStyleSheet("background-color: rgba(25, 98, 255, 25); font-weight: bold; color: #333; margin-bottom: 4px;")
        self.labelInfo.setWordWrap(True)
        self.labelInfo.setObjectName("labelInfo")
        self.verticalLayout.addWidget(self.labelInfo)

        self.btnUpdatePlot = QtWidgets.QPushButton(parent=self.panelLeft)
        self.btnUpdatePlot.setStyleSheet("""
            QPushButton#btnUpdatePlot {
                background-color: #4a90e2;
                color: white;
                border-radius: 6px;
                padding: 6px 12px;
                font-weight: bold;
            }
            QPushButton#btnUpdatePlot:hover {
                background-color: #357ab8;
            }
        """)
        self.btnUpdatePlot.setObjectName("btnUpdatePlot")
        self.verticalLayout.addWidget(self.btnUpdatePlot)

        # === ¬кладки ===
        self.tabWidget = QtWidgets.QTabWidget(parent=self.centralwidget)
        self.tabWidget.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.tabWidget.setObjectName("tabWidget")
        self.tabWidget.setStyleSheet("""
            QTabBar::tab {
                background: #eee;
                color: black;
                padding: 6px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: #fff;
                border: 1px solid #4a90e2;
            }
        """)

        self.tabPlot = QtWidgets.QWidget()
        self.tabPlot.setStyleSheet("color: rgb(0, 0, 0); background-color: #ffffff; border: 1px solid;")
        self.tabPlot.setObjectName("tabPlot")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.tabPlot)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.widgetPlotArea = QtWidgets.QWidget(parent=self.tabPlot)
        self.widgetPlotArea.setObjectName("widgetPlotArea")
        self.verticalLayout_2.addWidget(self.widgetPlotArea)
        self.tabWidget.addTab(self.tabPlot, "Plot")

        self.tabArray = QtWidgets.QWidget()
        self.tabArray.setStyleSheet("color: rgb(0, 0, 0); background-color: rgb(255, 255, 255); border: 1px solid;")
        self.tabArray.setObjectName("tabArray")
        self.tableView = QtWidgets.QTableView(parent=self.tabArray)
        self.tableView.setObjectName("tableView")
        layoutArray = QtWidgets.QVBoxLayout(self.tabArray)
        layoutArray.addWidget(self.tableView)
        self.tabWidget.addTab(self.tabArray, "Array")

        # === Adding into layout ===
        self.mainLayout.addWidget(self.panelLeft)
        self.mainLayout.addWidget(self.tabWidget)


        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setObjectName("menubar")
        self.menuFile = QtWidgets.QMenu(parent=self.menubar)
        self.menuFile.setObjectName("menuFile")
        self.menuView = QtWidgets.QMenu(parent=self.menubar)
        self.menuView.setObjectName("menuView")
        self.menuSettings = QtWidgets.QMenu(parent=self.menubar)
        self.menuSettings.setObjectName("menuSettings")
        self.menuHelp = QtWidgets.QMenu(parent=self.menubar)
        self.menuHelp.setObjectName("menuHelp")
        self.menuLayout = QtWidgets.QMenu(parent=self.menubar)
        self.menuLayout.setObjectName("menuLayout")
        self.menubar.setStyleSheet("background-color: #f0f0f0; color: black;")

        MainWindow.setMenuBar(self.menubar)

        self.actionOpenLocalFile = QtGui.QAction(parent=MainWindow)
        self.actionOpenLocalFile.setObjectName("actionOpenLocalFile")
        self.actionOpenRemoteFile = QtGui.QAction(parent=MainWindow)
        self.actionOpenRemoteFile.setObjectName("actionOpenRemoteFile")
        self.menuFile.setTitle("File")
        self.menuView.setTitle("View")
        self.menuLayout.setTitle("Layout")
        self.menuSettings.setTitle("Settings")
        self.menuHelp.setTitle("Help")
        self.actionOpenLocalFile.setText("Open Local File")
        self.actionOpenRemoteFile.setText("Open Remote File")
        self.menuFile.addAction(self.actionOpenLocalFile)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionOpenRemoteFile)
        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuView.menuAction())
        self.menubar.addAction(self.menuLayout.menuAction())
        self.menubar.addAction(self.menuSettings.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())
        MainWindow.setMenuBar(self.menubar)

        self.retranslateUi(MainWindow)
        self.tabWidget.setCurrentIndex(1)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tabPlot), _translate("MainWindow", "Plot"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tabArray), _translate("MainWindow", "Array"))
        self.btnUpdatePlot.setText(_translate("MainWindow", "Update Plot"))
        self.labelArray.setText(_translate("MainWindow", "Array"))
        self.labelProjection.setText(_translate("MainWindow", "Projection"))
        self.labelScale.setText(_translate("MainWindow", "Scale"))
        self.labelInfo.setText(_translate("MainWindow", "No data loaded"))
        