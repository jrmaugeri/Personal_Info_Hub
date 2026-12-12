from PySide6.QtWidgets import QFrame
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QPushButton
from app.models.source import Source


class SourceCard(QFrame):

    delete_requested = Signal(object)

    def __init__(self, source: Source):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel(source.name)

        title.setStyleSheet(
            """
            font-size: 18px;
            font-weight: bold;
            """
        )

        layout.addWidget(title)

        layout.addWidget(
            QLabel(f"Type: {source.source_type}")
        )

        layout.addWidget(
            QLabel(f"Collection: {source.collection.name}")
        )

        layout.addWidget(
            QLabel(f"Status: {source.status}")
        )

        self.edit_requested = Signal(object)
        self.delete_requested = Signal(object)

        self.edit_button = QPushButton("Edit Source")
        self.edit_button.clicked.connect(self.request_edit)

        layout.addWidget(
            self.edit_button
        )

        def request_edit(self):

            self.edit_requested.emit(
                self.source
            )