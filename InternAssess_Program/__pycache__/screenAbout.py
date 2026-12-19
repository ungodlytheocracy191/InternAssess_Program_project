# import 
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, 
    QRadioButton, QPushButton, QLabel, QListWidget, QLineEdit, 
    QMessageBox)
from PyQt5.QtGui import (QFont)

from instr import *

class MyApp(QWidget):
    def __init__(self):
        #Window where the greeting is located in
        super().__init__()
        #Creating and configuring UI
        self.initUI()
        #Establishing connections between elements
        self.connects()
        #Sets what the window will look like
        self.set_appear()
        #Starts the app
        self.show()

    def initUI(self):
        #Creates graphic elements
        self.btn_start = QPushButton(txt_start, self)

    def connects(self):
        self.btn_start.clicked.connect(self.start_click)
        self.btn_about.clicked.connect(self.about_click)
        self.btn_customize.clicked.connect(self.customize_click)
        self.btn_quit.clicked.connect(self.close)

    def about_click(self):
        QMessageBox.information(self, "About the Workinator", "A program that helps you manage your tasks efficiently. <br> Decomposes your tasks and gives you work-oriented timers!")

    def customize_click(self):
        QMessageBox.information(self, "Customization options go here")

    def start_click(self):
        self.start_window = QWidget()
        self.start_window.setWindowTitle("Workinator")
        layout = QVBoxLayout(self.start_window)
        layout.addWidget(QLabel("Welcome!"))
        self.start_window.show()

    # ''' sets what the window will look like (label, size, location) '''
    def set_appear(self):
        self.setWindowTitle(txt_hello)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)