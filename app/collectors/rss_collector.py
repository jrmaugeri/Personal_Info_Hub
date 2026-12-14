import feedparser

from app.models.article import Article
from app.models.source import Source


class RSSCollector:

    @staticmethod
    def collect(
        source: Source
    ) -> list[Article]:

        feed = feedparser.parse(
            source.url
        )

        articles = []

        for entry in feed.entries:

            article = Article(
                title=entry.get(
                    "title",
                    "Untitled"
                ),
                url=entry.get(
                    "link",
                    ""
                ),
                source=source,
                summary=entry.get(
                    "summary",
                    ""
                ),
                published_date=entry.get(
                    "published",
                    entry.get("updated",""),
                )            
            )
                

            articles.append(
                article
            )

        return articles