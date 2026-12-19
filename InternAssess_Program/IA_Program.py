# import 
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox, 
    QRadioButton, QPushButton, QLabel, QListWidget, QLineEdit)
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
        self.btn_about = QPushButton(txt_about, self)
        self.btn_customize = QPushButton(txt_customize, self)
        self.btn_quit = QPushButton(txt_quit, self)
        self.hello_text = QLabel(txt_hello)
        
        self.layout_line = QVBoxLayout()
        self.layout_line.addWidget(self.hello_text, alignment = Qt.AlignCenter, size = 25)
        self.layout_line.addWidget(self.btn_start, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_about, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_customize, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_quit, alignment = Qt.AlignCenter)
        
        self.setLayout(self.layout_line)

    def connects(self):
        self.btn_next.clicked.connect(self.next_click)
        pass

    # ''' sets what the window will look like (label, size, location) '''
    def set_appear(self):
        self.setWindowTitle(txt_hello)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

def main() -> None:
    app = QApplication([])
    mw = MyApp()
    app.exec_()

main()