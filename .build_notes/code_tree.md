personal-information-hub/
│
├── README.md
├── requirements.txt
├── .env
├── docker-compose.yml
│
├── config/
│   ├── settings.py
│   ├── logging.py
│   ├── database.py
│   ├── retention.py
│   └── constants.py
│
├── app/
│
│   ├── main.py
│   │
│   ├── api/
│   │   ├── collections.py
│   │   ├── sources.py
│   │   ├── discovery.py
│   │   ├── archive.py
│   │   ├── dashboard.py
│   │   ├── analytics.py
│   │   └── recommendations.py
│   │
│   ├── database/
│   │   ├── mongodb.py
│   │   ├── models/
│   │   │
│   │   ├── collection.py
│   │   ├── source.py
│   │   ├── article.py
│   │   ├── story_cluster.py
│   │   ├── retention_policy.py
│   │   ├── metrics.py
│   │   └── user_profile.py
│   │
│   ├── collections/
│   │   ├── manager.py
│   │   ├── classifier.py
│   │   ├── scoring.py
│   │   └── router.py
│   │
│   ├── sources/
│   │   ├── manager.py
│   │   ├── registry.py
│   │   ├── health.py
│   │   └── validator.py
│   │
│   ├── discovery/
│   │   ├── engine.py
│   │   ├── candidate_sources.py
│   │   ├── trust_scoring.py
│   │   ├── source_graph.py
│   │   └── approval_queue.py
│   │
│   ├── collectors/
│   │
│   │   ├── base/
│   │   │   └── collector.py
│   │   │
│   │   ├── rss/
│   │   │   └── rss_collector.py
│   │   │
│   │   ├── websites/
│   │   │   └── website_collector.py
│   │   │
│   │   ├── apis/
│   │   │   └── api_collector.py
│   │   │
│   │   └── forums/
│   │       └── forum_collector.py
│   │
│   ├── processing/
│   │   ├── parser.py
│   │   ├── cleaner.py
│   │   ├── summarizer.py
│   │   ├── keyword_extractor.py
│   │   ├── language_detector.py
│   │   └── metadata_extractor.py
│   │
│   ├── deduplication/
│   │
│   │   ├── engine.py
│   │   │
│   │   ├── source/
│   │   │   └── source_deduper.py
│   │   │
│   │   ├── url/
│   │   │   └── url_deduper.py
│   │   │
│   │   ├── content/
│   │   │   └── content_deduper.py
│   │   │
│   │   └── semantic/
│   │       └── semantic_deduper.py
│   │
│   ├── clustering/
│   │   ├── story_clusterer.py
│   │   ├── cluster_manager.py
│   │   └── similarity_engine.py
│   │
│   ├── archive/
│   │   ├── manager.py
│   │   ├── retention.py
│   │   ├── search.py
│   │   ├── export.py
│   │   └── lifecycle.py
│   │
│   ├── analytics/
│   │   ├── collector.py
│   │   ├── aggregations.py
│   │   ├── trends.py
│   │   ├── source_metrics.py
│   │   ├── collection_metrics.py
│   │   └── archive_metrics.py
│   │
│   ├── recommendations/
│   │   ├── engine.py
│   │   ├── feed_generator.py
│   │   ├── ranking.py
│   │   └── relevance.py
│   │
│   ├── embeddings/
│   │   ├── generator.py
│   │   ├── vector_store.py
│   │   └── similarity.py
│   │
│   ├── scheduler/
│   │   ├── jobs.py
│   │   ├── crawler_jobs.py
│   │   ├── archive_jobs.py
│   │   ├── analytics_jobs.py
│   │   └── discovery_jobs.py
│   │
│   └── dashboard/
│       ├── services/
│       │   ├── home.py
│       │   ├── sources.py
│       │   ├── collections.py
│       │   ├── archive.py
│       │   ├── discovery.py
│       │   └── analytics.py
│       │
│       └── widgets/
│           ├── summary_cards.py
│           ├── topic_distribution.py
│           ├── source_counts.py
│           ├── discovery_trends.py
│           └── archive_growth.py
│
├── frontend/
│
│   ├── src/
│   │
│   ├── pages/
│   │   ├── Dashboard.jsx
│   │   ├── Sources.jsx
│   │   ├── Collections.jsx
│   │   ├── Archive.jsx
│   │   ├── Discovery.jsx
│   │   └── Settings.jsx
│   │
│   ├── components/
│   │   ├── SourceTable.jsx
│   │   ├── CollectionCard.jsx
│   │   ├── AnalyticsChart.jsx
│   │   ├── StoryCard.jsx
│   │   └── MetricCard.jsx
│   │
│   └── services/
│       └── api.js
│
├── docs/
│
│   ├── architecture.md
│   ├── data_model.md
│   ├── discovery_engine.md
│   ├── deduplication.md
│   ├── dashboard_design.md
│   ├── roadmap.md
│   └── api_reference.md
│
├── tests/
│   ├── collectors/
│   ├── deduplication/
│   ├── discovery/
│   ├── archive/
│   └── analytics/
│
└── scripts/
    ├── initialize_database.py
    ├── backfill_embeddings.py
    ├── rebuild_clusters.py
    └── recalculate_metrics.py