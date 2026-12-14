from PySide6.QtCore import Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout
)

from app.models.article import Article


class ArticleCard(QFrame):

    read_state_changed = Signal(object)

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

        title_label.setOpenExternalLinks(False)

        title_label.linkActivated.connect(
            self.open_article
        )
        title_label.setStyleSheet(
            """
            color: #43A641;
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

        if article.published_date:

            layout.addWidget(
                QLabel(
                    f"Published: {article.published_date}"
                )
            )

        if article.summary:

            summary_label = QLabel(
                article.summary
            )

            summary_label.setWordWrap(True)

            layout.addWidget(
                summary_label
            )
        if not article.read:

            self.setStyleSheet(
                """
                border: 2px solid #5E5A5A;
                background-color: #A39695;
                """
            )
        self.read_button = QPushButton()

        self.update_read_button()

        self.read_button.clicked.connect(
            self.toggle_read
        )

        layout.addWidget(
            self.read_button
        )

    def open_article(
        self,
        url: str
    ) -> None:

        if not self.article.read:

            self.article.read = True

            self.update_read_button()

            self.read_state_changed.emit(
                self.article
            )

        QDesktopServices.openUrl(
            QUrl(url)
        )

    def update_read_button(self):

        if self.article.read:

            self.read_button.setText(
                "Mark Unread"
            )

            self.setStyleSheet(
                """
                border: 1px solid gray;
                """
            )

        else:

            self.read_button.setText(
                "Mark Read"
            )

            self.setStyleSheet(
                """
                border: 2px solid green;
                """
            )

    def toggle_read(self):

        self.article.read = (
            not self.article.read
        )

        self.update_read_button()

        self.read_state_changed.emit(
            self.article
        )
        