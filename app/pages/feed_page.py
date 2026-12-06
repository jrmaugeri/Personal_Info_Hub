from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QLineEdit
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QHBoxLayout

from app.widgets.metric_card import MetricCard
from app.widgets.story_card import StoryCard


class FeedPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        header = QLabel(
            "Intelligence Feed"
        )

        header.setStyleSheet(
            """
            font-size:28px;
            font-weight:bold;
            """
        )

        layout.addWidget(header)

        metrics_layout = QHBoxLayout()

        metrics_layout.addWidget(
            MetricCard(
                "Stories Today",
                42
            )
        )

        metrics_layout.addWidget(
            MetricCard(
                "High Priority",
                7
            )
        )

        metrics_layout.addWidget(
            MetricCard(
                "New Sources",
                3
            )
        )

        layout.addLayout(metrics_layout)

        search = QLineEdit()

        search.setPlaceholderText(
            "Search stories..."
        )

        layout.addWidget(search)


        layout.addStretch()