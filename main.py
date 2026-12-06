

import sys

from PySide6.QtWidgets import QApplication
from app.theme_manager import ThemeManager
from app.main_window import MainWindow
from app.theme_manager import ThemeManager


def main():
    app = QApplication(sys.argv)

    ThemeManager.load_theme(app,"dark")   
    
    window = MainWindow()
    window.show()

    sys.exit(app.exec())



if __name__ == "__main__":
    main()