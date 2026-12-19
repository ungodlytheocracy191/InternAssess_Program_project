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
        self.btn_about = QPushButton(txt_about, self)
        self.btn_customize = QPushButton(txt_customize, self)
        self.btn_quit = QPushButton(txt_quit, self)
        self.hello_text = QLabel(txt_hello)
        
        self.layout_line = QVBoxLayout()
        self.hello_text.setFont(QFont('Arial', 25))
        self.layout_line.addWidget(self.hello_text, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_start, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_about, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_customize, alignment = Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_quit, alignment = Qt.AlignCenter)
        
        self.setLayout(self.layout_line)

    def connects(self):
        self.btn_start.clicked.connect(self.start_click)
        self.btn_about.clicked.connect(self.about_click)
        self.btn_customize.clicked.connect(self.customize_click)
        self.btn_quit.clicked.connect(self.close)

    def about_click(self):
        QMessageBox.information(self, "About the Workinator", "A program that helps you manage your work and tasks efficiently. <br> <br> DECOMPOSE TASKS into micro-tasks, which you can complete at your own pace! <br> <br> WORK-ORIENTED TIMERS split working by the Pomodoro technique to structure your sessions!")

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

def main() -> None:
    app = QApplication([])
    mw = MyApp()
    app.exec_()

main()