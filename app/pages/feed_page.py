from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QScrollArea,
    QComboBox
)

from app.widgets.metric_card import MetricCard
from app.widgets.article_card import ArticleCard


class FeedPage(QWidget):

    def __init__(self, app_state):
        super().__init__()

        self.app_state = app_state

        self.layout = QVBoxLayout(self)

        # Header

        self.header = QLabel(
            "Intelligence Feed"
        )

        self.header.setStyleSheet(
            """
            font-size: 28px;
            font-weight: bold;
            """
        )

        self.layout.addWidget(
            self.header
        )

        # Metrics

        self.metrics_layout = QHBoxLayout()

        self.unread_metric = MetricCard(
            "Unread",
            0
        )

        self.article_metric = MetricCard(
            "Articles",
            0
        )

        self.source_metric = MetricCard(
            "Sources",
            0
        )

        self.metrics_layout.addWidget(
            self.unread_metric
        )

        self.metrics_layout.addWidget(
            self.article_metric
        )

        self.metrics_layout.addWidget(
            self.source_metric
        )

        self.layout.addLayout(
            self.metrics_layout
        )

        # Search

        self.search_box = QLineEdit()

        self.search_box.setPlaceholderText(
            "Search articles..."
        )

        self.search_box.textChanged.connect(
            self.refresh_feed
        )

        self.layout.addWidget(
            self.search_box
        )

        # Collection Filter

        self.collection_filter = QComboBox()

        self.collection_filter.addItem(
            "All Collections"
        )

        for collection in self.app_state.collections:

            self.collection_filter.addItem(
                collection.name
            )

        self.collection_filter.currentTextChanged.connect(
            self.refresh_feed
        )

        self.layout.addWidget(
            self.collection_filter
        )

        # Scroll Area

        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(
            True
        )

        self.feed_container = QWidget()

        self.feed_layout = QVBoxLayout(
            self.feed_container
        )

        self.scroll_area.setWidget(
            self.feed_container
        )

        self.layout.addWidget(
            self.scroll_area,
            stretch=1
        )

        self.refresh_feed()

    def refresh_feed(self):

        while self.feed_layout.count():

            item = self.feed_layout.takeAt(0)

            if item.widget():

                item.widget().deleteLater()

        search_text = (
            self.search_box.text()
            .lower()
            .strip()
        )

        selected_collection = (
            self.collection_filter.currentText()
        )

        unread_articles = [
            article
            for article in self.app_state.articles
            if not article.read
        ]

        read_articles = [
            article
            for article in self.app_state.articles
            if article.read
        ]

        display_articles = (
            unread_articles +
            read_articles
        )

        displayed_count = 0

        for article in display_articles:

            if (
                search_text
                and search_text not in article.title.lower()
            ):
                continue

            if (
                selected_collection != "All Collections"
                and article.source.collection.name
                != selected_collection
            ):
                continue

            self.feed_layout.addWidget(
                ArticleCard(article)
            )

            displayed_count += 1

        if displayed_count == 0:

            self.feed_layout.addWidget(
                QLabel(
                    "No Articles Found"
                )
            )

        self.feed_layout.addStretch()