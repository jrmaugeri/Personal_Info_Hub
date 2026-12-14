from app.collectors.rss_collector import RSSCollector
from app.models.source import Source
from app.models.article import Article


class CollectorManager:

    @staticmethod
    def collect_source(
        source: Source
    ) -> list[Article]:

        if source.source_type == "RSS":

            return RSSCollector.collect(
                source
            )

        return []