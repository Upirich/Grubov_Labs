from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QListWidget,
    QMessageBox, QListWidgetItem
)
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        self.init_ui()
        self.connect_signals()
        self.update_counter()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        self.label_title = QLabel("Новая задача")
        
        input_layout = QHBoxLayout()
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Название задачи")
        self.btn_add = QPushButton("Добавить")
        input_layout.addWidget(self.line_edit)
        input_layout.addWidget(self.btn_add)
        self.list_widget = QListWidget()
        self.list_widget.setSelectionMode(QListWidget.SelectionMode.SingleSelection)

        buttons_layout = QHBoxLayout()
        self.btn_delete = QPushButton("Удалить")
        self.btn_clear = QPushButton("Очистить всё")
        buttons_layout.addWidget(self.btn_delete)
        buttons_layout.addWidget(self.btn_clear)

        self.label_counter = QLabel("Количество задач: 0")

        main_layout.addWidget(self.label_title)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.list_widget)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.label_counter)

    def connect_signals(self):
        self.btn_add.clicked.connect(self.add_task)
        
        self.line_edit.returnPressed.connect(self.add_task)
        
        self.btn_delete.clicked.connect(self.delete_task)
        
        self.btn_clear.clicked.connect(self.clear_tasks)

        self.list_widget.itemDoubleClicked.connect(self.edit_task)

    def add_task(self):
        text = self.line_edit.text().strip()
        
        if not text:
            QMessageBox.warning(self, "Ошибка", "Введите название задачи")
            return
        
        item = QListWidgetItem(text)
        
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        item.setCheckState(Qt.CheckState.Unchecked)
        
        self.list_widget.addItem(item)
        self.line_edit.clear()

        self.update_counter()

    def delete_task(self):
        current_row = self.list_widget.currentRow()
        
        if current_row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления")
            return

        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Вы уверены, что хотите удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.list_widget.takeItem(current_row)
            self.update_counter()

    def clear_tasks(self):
        if self.list_widget.count() == 0:
            return
            
        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Вы уверены, что хотите очистить весь список задач?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.list_widget.clear()
            self.update_counter()

    def update_counter(self):
        count = self.list_widget.count()
        self.label_counter.setText(f"Количество задач: {count}")

        if count == 0:
            self.setWindowTitle("Менеджер задач")
        else:
            self.setWindowTitle(f"Менеджер задач ({count})")

    def edit_task(self, item):
        from PyQt6.QtWidgets import QInputDialog
        new_text, ok = QInputDialog.getText(
            self, "Редактирование", "Изменить задачу:", 
            QLineEdit.EchoMode.Normal, item.text()
        )
        if ok and new_text.strip():
            item.setText(new_text.strip())