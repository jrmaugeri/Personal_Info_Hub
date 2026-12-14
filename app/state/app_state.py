from app.persistence.data_manager import (
    load_collections,
    load_sources,
    load_articles
)

class AppState:

    def __init__(self):

        self.collections = load_collections()

        self.sources = load_sources(self.collections)

        self.articles = load_articles(self.sources)