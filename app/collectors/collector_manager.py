from app.collectors.rss_collector import (
    RSSCollector
)


class CollectorManager:

    @staticmethod
    def collect(source):

        if source.source_type == "RSS":

            return RSSCollector.collect(
                source
            )

        return []