

from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)

from app.models.collection import Collection


class AddCollectionDialog(QDialog):

    def __init__(self,collection: Collection = None):
        super().__init__()

        self.setWindowTitle("Create Collection")

        layout = QVBoxLayout(self)

        # Collection Name
        layout.addWidget(QLabel("Name"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)

        # Description
        layout.addWidget(QLabel("Description"))
        self.description_input = QTextEdit()
        layout.addWidget(self.description_input)

        # Priority
        layout.addWidget(QLabel("Priority"))
        self.priority_input = QComboBox()
        self.priority_input.addItems([
            "Low",
            "Medium",
            "High"
        ])

        layout.addWidget(self.priority_input)

        # Color
        layout.addWidget(QLabel("Color"))
        self.color_input = QComboBox()
        self.color_input.addItems([
            "Blue",
            "Green",
            "Red",
            "Orange",
            "Purple"
        ])

        layout.addWidget(self.color_input)

        # Buttons
        button_row = QHBoxLayout()
            
        self.cancel_button = QPushButton("Cancel")
        self.save_button = QPushButton("Save")

        button_row.addWidget(self.cancel_button)
        button_row.addWidget(self.save_button)

        layout.addLayout(button_row)

        self.cancel_button.clicked.connect(
            self.reject
        )

        self.save_button.clicked.connect(
            self.accept
        )

        if collection:

            self.name_input.setText(
                collection.name
            )

            self.description_input.setPlainText(
                collection.description
            )

            self.priority_input.setCurrentText(
                collection.priority
            )

            self.color_input.setCurrentText(
                collection.color
            )

    def get_collection_data(self) -> Collection:
        return Collection(
            name=self.name_input.text(),
            description=self.description_input.toPlainText(),
            priority=self.priority_input.currentText(),
            color=self.color_input.currentText()
        )