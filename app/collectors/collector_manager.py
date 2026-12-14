from app.collectors.rss_collector import (
    RSSCollector
)
from app.persistence.data_manager import save_articles
from app.models.source import Source

class CollectorManager:

    @staticmethod
    def collect_source(
        self,
        source: Source
    ) -> None:

        collected_articles = (
            CollectorManager.collect(source)
        )

        existing_urls = {
            article.url
            for article in self.app_state.articles
        }

        new_articles = []

        for article in collected_articles:

            if article.url in existing_urls:
                continue

            new_articles.append(article)

        self.app_state.articles.extend(
            new_articles
        )

        save_articles(
            self.app_state.articles
        )

        print(
            f"Collected {len(new_articles)} new article(s)"
        )
