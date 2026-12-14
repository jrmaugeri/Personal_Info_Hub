from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QMessageBox

from app.dialogs.add_source_dialog import AddSourceDialog
from app.models.source import Source
from app.state.app_state import AppState
from app.widgets.source_card import SourceCard
from app.persistence.data_manager import save_sources
from app.collectors.collector_manager import CollectorManager
from app.persistence.data_manager import save_articles
from app.deduplication.article_deduper import ArticleDeduper

class SourcesPage(QWidget):

    def __init__(self, app_state: AppState):
        
        super().__init__()
        
        self.app_state = app_state

        self.layout = QVBoxLayout(self)

        # Page Title
        self.layout.addWidget(QLabel("Sources"))

        # New Source Button
        self.new_source_button = QPushButton("New Source")

        self.new_source_button.clicked.connect(self.create_source)
        
        self.layout.addWidget(self.new_source_button)

        self.layout.addStretch()

        for source in self.app_state.sources:
            self.add_source_card(source)

    def create_source(self):

        dialog = AddSourceDialog(self.app_state)

        if dialog.exec():

            source = dialog.get_source_data()
            save_sources([*self.app_state.sources, source])
            self.app_state.sources.append(source)
            self.add_source_card(source)

    # Add source card to layout and connect signals for edit, delete, and collect actions
    def add_source_card(
            self,
            source: Source
        ) -> None:

            card = SourceCard(source)

            card.collect_requested.connect(
                self.collect_source
            )

            card.edit_requested.connect(
                self.edit_source
            )

            card.delete_requested.connect(
                self.delete_source
            )

            self.layout.insertWidget(
                self.layout.count() - 1,
                card
            )

    def delete_source(self, source: Source) -> None:

        reply = QMessageBox.question(
            self,
            "Delete Source",
            f"Delete '{source.name}'?",
            QMessageBox.Yes |
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:

            self.app_state.sources.remove(
                source
            )

            save_sources(
                self.app_state.sources
            )

            self.refresh_sources()

    def refresh_sources(self):

        while self.layout.count() > 2:

            item = self.layout.takeAt(2)

            if item.widget():

                item.widget().deleteLater()

        self.layout.addStretch()

        for source in self.app_state.sources:

            self.add_source_card(
                source
            )

    def edit_source(self,source: Source) -> None:

        dialog = AddSourceDialog(
            self.app_state,
            source
        )

        if not dialog.exec():
            return

        updated_source = (
            dialog.get_source_data()
        )

        index = self.app_state.sources.index(
            source
        )

        self.app_state.sources[index] = (
            updated_source
        )

        save_sources(
            self.app_state.sources
        )

        self.refresh_sources()

        articles = CollectorManager.collect(
                self.source
            )

        self.app_state.articles.extend(
            articles
        )

        save_articles(
            self.app_state.articles
        )

    def collect_source(
        self,
        source: Source
    ) -> None:

        collected_articles = (
            CollectorManager.collect_source(
                source
            )
        )

        existing_urls = {
            article.url
            for article in self.app_state.articles
        }

        new_articles = [
            article
            for article in collected_articles
            if article.url not in existing_urls
        ]

        self.app_state.articles.extend(
            new_articles
        )

        save_articles(
            self.app_state.articles
        )

        print(
            f"Collected {len(new_articles)} new article(s)"
        )