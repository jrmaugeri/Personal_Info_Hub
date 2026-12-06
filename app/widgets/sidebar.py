from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QVBoxLayout

class Sidebar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.feed_button = QPushButton("Feed")
        self.collections_button = QPushButton("Collections")
        self.sources_button = QPushButton("Sources")
        self.archive_button = QPushButton("Archive")
        self.settings_button = QPushButton("Settings")


        layout.addWidget(self.feed_button)
        layout.addWidget(self.collections_button)
        layout.addWidget(self.sources_button)
        layout.addWidget(self.archive_button)
        layout.addWidget(self.settings_button)

        layout.addStretch()

     