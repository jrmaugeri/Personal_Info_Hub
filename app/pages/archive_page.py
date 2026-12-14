from PySide6.QtWidgets import (
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QWidget,
    QScrollArea
)

from app.widgets.article_card import ArticleCard
from app.persistence.data_manager import (
    save_articles
)
from email.utils import parsedate_to_datetime

class ArchivePage(QWidget):

    def __init__(
        self,
        app_state
    ):
        super().__init__()

        self.app_state = app_state

        # Main Page Layout

        self.layout = QVBoxLayout(self)

        # Title

        self.title = QLabel(
            "Archive"
        )

        self.title.setStyleSheet(
            """
            font-size: 24px;
            font-weight: bold;
            """
        )

        self.layout.addWidget(
            self.title
        )

        # Search Box

        self.search_box = QLineEdit()

        self.search_box.setPlaceholderText(
            "Search articles..."
        )

        self.search_box.textChanged.connect(
            self.refresh_articles
        )

        self.layout.addWidget(
            self.search_box
        )

        # Scroll Area

        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(
            True
        )

        self.article_container = QWidget()

        self.article_layout = QVBoxLayout(
            self.article_container
        )

        self.scroll_area.setWidget(
            self.article_container
        )

        self.layout.addWidget(
            self.scroll_area,
            stretch=1
        )

        self.refresh_articles()
        
    @staticmethod    
    def article_sort_key(article):

        if not article.published_date:
            return parsedate_to_datetime(
                "Thu, 01 Jan 1970 00:00:00 GMT"
            )

        try:
            return parsedate_to_datetime(
                article.published_date
            )
        except Exception:
            return parsedate_to_datetime(
                "Thu, 01 Jan 1970 00:00:00 GMT"
            )
        
    def refresh_articles(self):

        # Clear current article widgets

        while self.article_layout.count():

            item = self.article_layout.takeAt(0)

            if item.widget():

                item.widget().deleteLater()

        search_text = (
            self.search_box.text()
            .lower()
            .strip()
        )

        article_count = 0

        sorted_articles = sorted(
            self.app_state.articles,
            key=self.article_sort_key,
            reverse=True
        )

        for article in sorted_articles:

            if (
                search_text
                and search_text not in article.title.lower()
            ):
                continue

            card = ArticleCard(
                article
            )

            card.read_state_changed.connect(
                self.save_article_state
            )

            self.article_layout.addWidget(
                card
            )

            article_count += 1

        if article_count == 0:

            self.article_layout.addWidget(
                QLabel(
                    "No Articles Found"
                )
            )

        self.article_layout.addStretch()

    def save_article_state(
        self,
        article
    ):

        save_articles(
            self.app_state.articles
        )