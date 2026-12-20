from PyQt5.QtCore import (Qt, QTimer, QTime, QLocale)
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, 
    QRadioButton, QPushButton, QLabel, QListWidget, QLineEdit)
from PyQt5.QtGui import (QDoubleValidator, QIntValidator, QFont)

from instr import *

class screenCustomize(QWidget):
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
        #creates graphic elements
        # self.questionnary = AllQuestions()
        self.btn_next = QPushButton(txt_sendresults, self)

    def connects(self):

    def set_appear(self):

    def show(self):