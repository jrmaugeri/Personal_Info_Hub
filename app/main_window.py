from PySide6.QtWidgets import QMainWindow
from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QHBoxLayout
from PySide6.QtWidgets import QStackedWidget

from app.pages.archive_page import ArchivePage
from app.pages.collections_page import CollectionsPage
from app.pages.settings_page import SettingsPage
from app.pages.sources_page import SourcesPage
from app.widgets.sidebar import Sidebar
from app.pages.feed_page import FeedPage
from app.state.app_state import AppState
from app.pages.archive_page import ArchivePage
from app.widgets.article_card import ArticleCard

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.app_state = AppState()
        # Main window display parameters
        self.setWindowTitle("Personal Information Hub")
        self.resize(1400, 900)

        # Displayed widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QHBoxLayout(central_widget)

        # Sidebar imports sidebar
        sidebar = Sidebar()

        # defining pages
        self.page_stack = QStackedWidget()
        self.feed_page = FeedPage(self.app_state)
        self.collections_page = CollectionsPage(self.app_state)
        self.sources_page = SourcesPage( self.app_state)
        self.collections_page.sources_changed.connect(
            self.sources_page.refresh_sources
        )
        self.archive_page = ArchivePage(
            self.app_state
        )
        self.settings_page = SettingsPage()

        # adding pages to page stack 
        self.page_stack.addWidget(self.feed_page)
        self.page_stack.addWidget(self.collections_page)
        self.page_stack.addWidget(self.sources_page)
        self.page_stack.addWidget(self.archive_page)
        self.page_stack.addWidget(self.settings_page)

        # connecting buttons to pages 
        sidebar.feed_button.clicked.connect(
            lambda:
                self.page_stack.setCurrentWidget(
                self.feed_page
                            )
                        )
        
        sidebar.collections_button.clicked.connect(
            lambda:
                self.page_stack.setCurrentWidget(
                self.collections_page
                            )
                        )
        
        sidebar.sources_button.clicked.connect(
            lambda:
                self.page_stack.setCurrentWidget(
                self.sources_page
                            )
                        )
        
        sidebar.archive_button.clicked.connect(
            lambda:
                self.page_stack.setCurrentWidget(
                self.archive_page
                            )
                        )

        sidebar.settings_button.clicked.connect(
            lambda:
                self.page_stack.setCurrentWidget(
                self.settings_page
                            )
                        )

        # Adding Sidebar and page stack 
        layout.addWidget(sidebar, 1)
        layout.addWidget(self.page_stack, 5)