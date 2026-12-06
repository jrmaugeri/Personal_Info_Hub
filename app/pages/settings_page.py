from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QComboBox
from PySide6.QtWidgets import QPushButton

from PySide6.QtWidgets import QApplication

from app.theme_manager import ThemeManager

class SettingsPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel(
            "Settings"
        )

        layout.addWidget(title)

        layout.addWidget(
            QLabel("Theme")
        )

        self.theme_selector = QComboBox()

        self.theme_selector.addItems(
            [
                "dark",
                "light"
            ]
        )

        layout.addWidget(
            self.theme_selector
        )

        apply_button = QPushButton(
            "Apply Theme"
        )

        apply_button.clicked.connect(
            self.apply_theme
        )

        layout.addWidget(
            apply_button
        )

        layout.addStretch()

    def apply_theme(self):

        theme = (
            self.theme_selector.currentText()
        )

        ThemeManager.load_theme(
            QApplication.instance(),
            theme
        )