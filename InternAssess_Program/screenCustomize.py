from PyQt5.QtCore import (Qt, QTimer, QTime, QLocale)
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout, QGroupBox,
    QRadioButton, QPushButton, QLabel, QListWidget, QListWidgetItem,
    QDialog, QDialogButtonBox)
from PyQt5.QtGui import (QDoubleValidator, QIntValidator, QFont)
from typing import Callable

from instr import *

class screenCustomize(QWidget):
    def __init__(self, on_back: Callable[[], None]):
        super().__init__()
        self.on_back = on_back
        self.task_templates = {
            "Write an essay": [
                "Choose a topic",
                "Find sources",
                "Draft an outline",
            ],
            "Prepare for a test": [
                "List the topics to study",
                "Review notes",
                "Try practice questions",
            ],
        }
        self.initUI()
        self.set_appear()
        self.show()

    def initUI(self):
        self.title = QLabel(txtCustomize_title, self)
        self.layout_line = QVBoxLayout()
        self.layout_line.addWidget(self.title, alignment=Qt.AlignCenter)

        self.btn_back = QPushButton("Back", self)
        self.btn_back.clicked.connect(self.return_to_main)
        self.layout_line.addWidget(self.btn_back, alignment=Qt.AlignCenter)

        for task_name in self.task_templates:
            button = QPushButton(task_name, self)
            button.clicked.connect(
                lambda checked=False, name=task_name: self.edit_microtasks(name)
            )
            self.layout_line.addWidget(button)

        self.setLayout(self.layout_line)

    def return_to_main(self, checked=False):
        self.close()
        self.on_back()

    def edit_microtasks(self, task_name):
        dialog = QDialog(self)
        dialog.setWindowTitle(task_name)
        dialog_layout = QVBoxLayout(dialog)

        task_list = QListWidget(dialog)
        for task_text in self.task_templates[task_name]:
            item = QListWidgetItem(task_text)
            item.setFlags(item.flags() | Qt.ItemIsEditable)
            task_list.addItem(item)
        dialog_layout.addWidget(task_list)

        add_button = QPushButton("Add micro-task", dialog)
        remove_button = QPushButton("Remove selected", dialog)
        task_actions = QHBoxLayout()
        task_actions.addWidget(add_button)
        task_actions.addWidget(remove_button)
        dialog_layout.addLayout(task_actions)

        def add_microtask():
            item = QListWidgetItem("New micro-task")
            item.setFlags(item.flags() | Qt.ItemIsEditable)
            task_list.addItem(item)
            task_list.setCurrentItem(item)
            task_list.editItem(item)

        def remove_microtask():
            row = task_list.currentRow()
            if row >= 0:
                task_list.takeItem(row)

        add_button.clicked.connect(add_microtask)
        remove_button.clicked.connect(remove_microtask)

        buttons = QDialogButtonBox(
            QDialogButtonBox.Save | QDialogButtonBox.Cancel,
            parent=dialog,
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        dialog_layout.addWidget(buttons)

        if dialog.exec_() == QDialog.Accepted:
            self.task_templates[task_name] = [
                task_list.item(index).text()
                for index in range(task_list.count())
            ]

    def set_appear(self):
        self.setWindowTitle(txtCustomize_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)
