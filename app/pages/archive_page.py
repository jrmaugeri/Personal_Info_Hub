
from PySide6.QtWidgets import (
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QWidget,
    QScrollArea,
    QWidget)

from app.widgets.article_card import (
    ArticleCard
)


class ArchivePage(QWidget):

    def __init__(
        self,
        app_state
    ):
        super().__init__()

        self.app_state = app_state

        self.layout = QVBoxLayout(self)
        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(
            True
        )
        self.layout.addWidget(
            self.scroll_area
        )
        self.article_container = QWidget()

        self.article_layout = QVBoxLayout(
            self.article_container
        )

        self.scroll_area.setWidget(
            self.article_container
        )
        title = QLabel(
            "Archive"
        )

        title.setStyleSheet(
            """
            font-size: 24px;
            font-weight: bold;
            """
        )

        self.layout.addWidget(title)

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

        self.refresh_articles()

    def refresh_articles(self):

        while self.layout.count() > 2:

            item = self.layout.takeAt(2)

            if item.widget():

                item.widget().deleteLater()

        search_text = (
            self.search_box.text()
            .lower()
            .strip()
        )

        article_count = 0

        for article in self.app_state.articles:

            if (
                search_text
                and search_text not in article.title.lower()
            ):
                continue

            self.article_layout.addWidget(
                ArticleCard(article)
            )

            article_count += 1

        if article_count == 0:

            self.article_layout.addWidget(
                QLabel(
                    "No Articles Found"
                )
            )

        self.layout.addStretch()