from PySide6.QtWidgets import QFrame
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout


class StoryCard(QFrame):

    def __init__(
        self,
        title,
        category,
        summary,
        sources
    ):
        super().__init__()

        self.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(self)

        title_label = QLabel(title)

        title_label.setStyleSheet(
            """
            font-weight:bold;
            font-size:16px;
            """
        )

        category_label = QLabel(category)

        source_label = QLabel(
            f"{sources} Sources"
        )

        summary_label = QLabel(summary)
        summary_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(category_label)
        layout.addWidget(source_label)
        layout.addWidget(summary_label)