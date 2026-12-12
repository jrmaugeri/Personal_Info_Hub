from dataclasses import replace

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox
from PySide6.QtWidgets import QDialog
from PySide6.QtWidgets import QDialogButtonBox
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QMessageBox

from app.dialogs.add_collection_dialog import AddCollectionDialog
from app.models.collection import Collection
from app.state.app_state import AppState
from app.widgets.collection_card import CollectionCard
from app.persistence.data_manager import save_collections, save_sources


class CollectionsPage(QWidget):

    sources_changed = Signal()

    def __init__(self, app_state: AppState):
        super().__init__()

        self.app_state = app_state

        self.layout = QVBoxLayout(self)

        self.layout.addWidget(QLabel("Collections"))

        self.new_collection_button = QPushButton("New Collection")

        self.new_collection_button.clicked.connect(self.create_collection)

        self.layout.addWidget(self.new_collection_button)

        self.layout.addStretch()

        for collection in self.app_state.collections:
            self.add_collection_card(collection)

    def create_collection(self):

        dialog = AddCollectionDialog()

        if dialog.exec():

            collection = dialog.get_collection_data()

            save_collections([*self.app_state.collections, collection])
            self.app_state.collections.append(collection)

            self.add_collection_card(collection)


    def add_collection_card(self, collection: Collection) -> None:
        source_count = sum(
            source.collection is collection
            for source in self.app_state.sources
        )
        card = CollectionCard(
            collection,
            source_count,
            0
        )

        card.delete_requested.connect(self.delete_collection)
        card.edit_requested.connect(self.edit_collection)

        self.layout.insertWidget(
            self.layout.count() - 1,
            card
        )

    def delete_collection(self, collection: Collection) -> None:
        attached_sources = [
            source for source in self.app_state.sources
            if source.collection is collection
        ]

        if attached_sources:
            other_collections = [
                candidate for candidate in self.app_state.collections
                if candidate is not collection
            ]
            decision = QMessageBox(self)
            decision.setWindowTitle("Delete Collection")
            decision.setText(
                f"'{collection.name}' has {len(attached_sources)} source(s). "
                "Choose what to do with them."
            )
            delete_button = decision.addButton(
                "Delete Collection and Sources",
                QMessageBox.ButtonRole.DestructiveRole
            )
            reassign_button = None
            if other_collections:
                reassign_button = decision.addButton(
                    "Reassign Sources",
                    QMessageBox.ButtonRole.ActionRole
                )
            cancel_button = decision.addButton(
                QMessageBox.StandardButton.Cancel
            )
            decision.setDefaultButton(cancel_button)
            decision.exec()

            clicked_button = decision.clickedButton()
            if clicked_button is delete_button:
                remaining_sources = [
                    source for source in self.app_state.sources
                    if source.collection is not collection
                ]
            elif clicked_button is reassign_button:
                target_collection = self._choose_target_collection(
                    other_collections
                )
                if target_collection is None:
                    return

                remaining_sources = [
                    replace(source, collection=target_collection)
                    if source.collection is collection else source
                    for source in self.app_state.sources
                ]
            else:
                return
        else:
            reply = QMessageBox.question(
                self,
                "Delete Collection",
                f"Delete '{collection.name}'?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                return

        remaining_collections = [
            item for item in self.app_state.collections
            if item is not collection
        ]
        if attached_sources:
            save_sources(remaining_sources)
        save_collections(remaining_collections)

        if attached_sources:
            self.app_state.sources[:] = remaining_sources
            self.sources_changed.emit()
        self.app_state.collections[:] = remaining_collections
        self.refresh_collections()

    def _choose_target_collection(
        self,
        collections: list[Collection]
    ) -> Collection | None:
        dialog = QDialog(self)
        dialog.setWindowTitle("Reassign Sources")
        layout = QVBoxLayout(dialog)
        layout.addWidget(QLabel("Move the sources to:"))

        collection_input = QComboBox()
        for collection in collections:
            collection_input.addItem(collection.name, collection)
        layout.addWidget(collection_input)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return None

        target_collection = collection_input.currentData()
        if not isinstance(target_collection, Collection):
            raise RuntimeError("The selected collection is invalid.")
        return target_collection

    def refresh_collections(self) -> None:
        while self.layout.count() > 2:
            item = self.layout.takeAt(2)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self.layout.addStretch()

        for collection in self.app_state.collections:
            self.add_collection_card(collection)

    def edit_collection(self,collection: Collection) -> None:

        dialog = AddCollectionDialog(
            collection
        )

        if not dialog.exec():
            return

        updated_collection = (
            dialog.get_collection_data()
        )

        index = self.app_state.collections.index(
            collection
        )

        self.app_state.collections[index] = (
            updated_collection
        )

        save_collections(
            self.app_state.collections
        )

        self.refresh_collections()
        