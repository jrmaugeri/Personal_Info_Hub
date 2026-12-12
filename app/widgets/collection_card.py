from PySide6.QtWidgets import QFrame
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtCore import Signal

from app.models.collection import Collection


class CollectionCard(QFrame):

    
    delete_requested = Signal(object)
    edit_requested = Signal(object)

    def __init__(
        self,
        collection: Collection,
        sources: int,
        stories: int
    ):
        super().__init__()

        self.collection = collection
        layout = QVBoxLayout(self)
        title = QLabel(collection.name)
        title.setStyleSheet("""font-size:18px;font-weight:bold;""")
        layout.addWidget(title)

        layout.addWidget(
            QLabel(
                f"Priority: {collection.priority}"
            )
        )

        layout.addWidget(
            QLabel(
                f"Sources: {sources}"
            )
        )

        layout.addWidget(
            QLabel(
                f"Stories: {stories}"
            )
        )
# EDIT COLLECTION BUTTON
        self.edit_button = QPushButton("Edit Collection")
        self.edit_button.clicked.connect(
                lambda _checked=False: self.edit_requested.emit(self.collection))
        layout.addWidget(self.edit_button)

# DELETE COLLECTION BUTTON
        self.delete_button = QPushButton("Delete Collection")
        self.delete_button.clicked.connect(
            lambda _checked=False: self.delete_requested.emit(self.collection)
        )
        layout.addWidget(self.delete_button)

    def request_edit(self):
        self.edit_requested.emit(self.collection)