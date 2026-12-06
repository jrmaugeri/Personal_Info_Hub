from PySide6.QtWidgets import QFrame
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout


class MetricCard(QFrame):

    def __init__(self, title, value):
        super().__init__()

        self.setFrameShape(QFrame.StyledPanel)

        layout = QVBoxLayout(self)

        title_label = QLabel(title)
        value_label = QLabel(str(value))

        value_label.setStyleSheet(
            """
            font-size:24px;
            font-weight:bold;
            """
        )