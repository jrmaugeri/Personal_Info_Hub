from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout
)

from app.models.collection import Collection
from app.models.source import Source
from app.state.app_state import AppState


class AddSourceDialog(QDialog):

    def __init__(
        self,
        app_state: AppState,
        source: Source | None = None
    ):
        super().__init__()

        self.app_state = app_state
        self.source = source

        self.setWindowTitle("Add Source")

        layout = QVBoxLayout(self)

        # Source Name

        layout.addWidget(
            QLabel("Source Name")
        )

        self.name_input = QLineEdit()

        layout.addWidget(
            self.name_input
        )

        # URL

        layout.addWidget(
            QLabel("URL")
        )

        self.url_input = QLineEdit()

        layout.addWidget(
            self.url_input
        )

        # Source Type

        layout.addWidget(
            QLabel("Source Type")
        )

        self.type_input = QComboBox()

        self.type_input.addItems(
            [
                "RSS",
                "Website",
                "API"
            ]
        )

        layout.addWidget(
            self.type_input
        )

        # Collection

        layout.addWidget(
            QLabel("Collection")
        )

        self.collection_input = QComboBox()

        for collection in self.app_state.collections:

            self.collection_input.addItem(
                collection.name,
                collection
            )

        layout.addWidget(
            self.collection_input
        )

        # Populate existing source values
        # IMPORTANT: This must happen AFTER widgets exist

        if source is not None:

            self.name_input.setText(
                source.name
            )

            self.url_input.setText(
                source.url
            )

            self.type_input.setCurrentText(
                source.source_type
            )

            index = self.collection_input.findText(
                source.collection.name
            )

            if index >= 0:

                self.collection_input.setCurrentIndex(
                    index
                )

        # Buttons

        button_layout = QHBoxLayout()

        self.save_button = QPushButton(
            "Save"
        )

        self.save_button.setEnabled(
            bool(self.app_state.collections)
        )

        cancel_button = QPushButton(
            "Cancel"
        )

        self.save_button.clicked.connect(
            self.accept
        )

        cancel_button.clicked.connect(
            self.reject
        )

        button_layout.addWidget(
            cancel_button
        )

        button_layout.addWidget(
            self.save_button
        )

        layout.addLayout(
            button_layout
        )

    def get_source_data(self) -> Source:
        collection = self.collection_input.currentData()
        if not isinstance(collection, Collection):
            raise ValueError("A source must belong to a collection.")

        return Source(
            name=self.name_input.text(),
            url=self.url_input.text(),
            source_type=self.type_input.currentText(),
            collection=collection
        )