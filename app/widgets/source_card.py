from PySide6.QtWidgets import QFrame
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtCore import Signal
from PySide6.QtWidgets import QPushButton
from app.models.source import Source


class SourceCard(QFrame):
    # Signals for edit, delete, and collect actions
    edit_requested = Signal(object)
    delete_requested = Signal(object)
    collect_requested = Signal(object) 
    
    # Initializer for the SourceCard class 
    def __init__(self, source: Source):
        super().__init__()
        self.source = source

        # Create a vertical layout for the card
        layout = QVBoxLayout(self)
        # Store the source object in the instance
        title = QLabel(source.name)
        # Set the style for the title label
        title.setStyleSheet(
            """
            font-size: 18px;
            font-weight: bold;
            """
        )
        layout.addWidget(title)

        # Displaying source details in the card
        layout.addWidget(QLabel(f"Type: {source.source_type}"))
        layout.addWidget(QLabel(f"Collection: {source.collection.name}"))
        layout.addWidget(QLabel(f"Status: {source.status}"))

        # Edit button to trigger the edit_requested signal
        self.edit_button = QPushButton("Edit Source")
        self.edit_button.clicked.connect(self.request_edit)
        layout.addWidget(self.edit_button)

        # collect button to trigger the collect_requested signal
        self.collect_button = QPushButton("Collect Now")
        self.collect_button.clicked.connect(self.request_collect)
        layout.addWidget(self.collect_button)

        # Delete button to trigger the delete_requested signal
        self.delete_button = QPushButton("Delete Source")
        self.delete_button.clicked.connect(self.request_delete)
        layout.addWidget(self.delete_button)

    # Request Edit to emit the edit_requested signal with the source as an argument
    def request_edit(self):
        self.edit_requested.emit(
            self.source
        )
    # Request Collect to emit the collect_requested signal with the source as an argument
    def request_collect(self):
        self.collect_requested.emit(
            self.source
        )
    def request_delete(self):
        self.delete_requested.emit(
            self.source
        )