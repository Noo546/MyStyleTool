from PySide6 import QtCore, QtGui, QtWidgets
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = "C:/Users/ICT68/Documents/maya/2025/scripts"

class MystyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('My Tool')
		self.resize(300,100)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet('background-color: qlineargradient(x1:0, y1:0 , x2:1, y2:1, stop:0 #472E00, stop:1 #000000);')


		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/MystyleTool/Image/001")
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(128,128),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
			)
		self.imageLabel.setPixmap(scaled_pixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)
		self.mainLayout.addWidget(self.imageLabel)

		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)
		self.nameLabel = QtWidgets.QLabel('Name :')
		self.namelineEdit = QtWidgets.QLineEdit()
		self.nameLayout.addWidget(self.nameLabel)
		self.nameLayout.addWidget(self.namelineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.createButton = QtWidgets.QPushButton('Create')
		self.createButton.setStyleSheet(
			'''
				QPushButton{
					background-color: #EE7B30;
					color: white;
					border-radius: 10px;
					font-size: 16 px;
					padding: 8px;
					font-family: Papyrus;
					font-weighr: bold; 
				}
				QPushButton:hover{
					background-color: white:
				)
				QPushButton:pressed{
					background-color: #D1B490:
				}
				}

			'''
		)
		self.cancelButton = QtWidgets.QPushButton('Cancel')
		self.cancelButton.setStyleSheet(
			'''
				QPushButton{
					background-color: #EE7B30;
					color: white;
					border-radius: 10px;
					font-size: 16 px;
					padding: 8px;
					font-family: Papyrus;
					font-weighr: bold; 
				}
				QPushButton:hover{
					background-color: white:
				)
				QPushButton:pressed{
					background-color: #D1B490:
				}
				}

			'''
		)
		self.buttonLayout.addWidget(self.createButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayout.addStretch()

def run():
	global ui
	try :
		ui.close()
	except:
		pass

	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
	ui = MystyleToolDialog(parent=ptr)
	ui.show()
