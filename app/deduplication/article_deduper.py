class ArticleDeduper:

    @staticmethod
    def remove_duplicates(
        existing_articles,
        collected_articles
    ):

        existing_urls = {
            article.url
            for article in existing_articles
        }

        return [
            article
            for article in collected_articles
            if article.url not in existing_urls
        ]