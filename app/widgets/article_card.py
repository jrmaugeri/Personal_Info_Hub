from PySide6.QtCore import Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout
)

from app.models.article import Article


class ArticleCard(QFrame):

    def __init__(
        self,
        article: Article
    ):
        super().__init__()

        self.article = article
        layout = QVBoxLayout(self)

        title_label = QLabel()
        title_label.setText(
            f'<a href="{article.url}">{article.title}</a>'
        )

        title_label.setOpenExternalLinks(True)
        title_label.setStyleSheet(
            """
            font-size: 16px;
            font-weight: bold;
            """
        )

        layout.addWidget(
            title_label
        )

        layout.addWidget(
            QLabel(
                f"Source: {article.source.name}"
            )
        )

        layout.addWidget(
            QLabel(
                f"Collection: {article.source.collection.name}"
            )
        )

        if article.summary:

            layout.addWidget(
                QLabel(
                    article.summary
                )
            )

        layout.addWidget(
            QLabel(
                f"Read: {'Yes' if article.read else 'No'}"
            )
        )