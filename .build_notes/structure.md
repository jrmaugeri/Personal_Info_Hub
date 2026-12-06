# Personal Information Hub
Version: 0.1

---

# Purpose

Personal Information Hub (PIH) is an intelligence collection, discovery,
archival, and presentation platform.

The system continuously gathers information from approved and discovered
sources and presents curated intelligence through a graphical dashboard.

Primary goals:

- Personal news aggregation
- Long-term archival
- Topic monitoring
- Source discovery
- Trend detection
- Duplicate elimination
- Personalized relevance scoring

---

# Core Principles

1. GUI First
2. Database Driven
3. Source Agnostic
4. Archive Friendly
5. Extensible
6. Duplicate Resistant
7. User Controlled

---

# High-Level Architecture

User
  ↓

Dashboard / GUI
  ↓

API Layer
  ↓

Services
  ├── Collection Service
  ├── Source Service
  ├── Discovery Service
  ├── Scraping Service
  ├── Processing Service
  ├── Archive Service
  ├── Analytics Service
  └── Recommendation Service

  ↓

Database

---

# Workspace Model

workspace

  collections
  sources
  dashboards
  discovery_rules
  retention_policies

Example:

Workspace:
    Joseph Personal Intelligence Hub

---

# Collections

Collections define what the system monitors.

Examples:

- AI
- Data Engineering
- Cybersecurity
- Aerospace
- Syracuse Local
- Job Market

Collection Fields

id
name
description
enabled
priority
retention_policy
created_date

---

# Sources

Sources provide information.

Source Types:

- RSS
- Website
- API
- Forum
- Social Feed
- News Feed
- Government Data
- Manual Source

Fields:

id
name
domain
source_type
status
trust_score
enabled
last_crawled

---

# Discovery Rules

Discovery rules find new information sources.

Fields:

id
name
enabled

seed_sources

minimum_mentions

minimum_trust_score

auto_approve

allowed_domains

blocked_domains

---

# Retention Policies

Policy Types

Permanent

Rolling 30 Day

Rolling 90 Day

Rolling Year

No Archive

Fields

policy_id
policy_name
expiration_days

archive_raw

archive_processed

archive_embeddings

---

# Article Lifecycle

DISCOVERED
      ↓
FETCHED
      ↓
PARSED
      ↓
DEDUPLICATED
      ↓
CLASSIFIED
      ↓
SCORED
      ↓
ARCHIVED
      ↓
PRESENTED

---

# Deduplication Engine

Purpose:

Prevent redundant source storage and redundant content storage.

## Level 1

Source Deduplication

Identity:

normalized_domain

Example:

news.ycombinator.com
NEWS.YCOMBINATOR.COM

Result:

Single source record

---

## Level 2

URL Deduplication

Identity:

url_hash

Result:

One article per URL

---

## Level 3

Content Deduplication

Identity:

content_hash

Generated From:

cleaned_body_text

Result:

One stored document

Multiple discovery paths retained

---

## Level 4

Semantic Deduplication

Identity:

embedding_similarity

Threshold:

configurable

Result:

Story clustering

Example:

Story:
    OpenAI releases model

Articles:
    Reuters
    Verge
    Reddit
    Hacker News

---

# Archive Model

Document Fields

document_id

title

summary

full_text

url

url_hash

content_hash

publication_date

collection_id

source_id

retention_policy

relevance_score

story_cluster_id

archive_status

created_timestamp

discovered_timestamp

---

# Analytics System

Daily Metrics

articles_collected

articles_archived

duplicates_removed

active_sources

new_sources

failed_sources

story_clusters_created

processing_failures

---

# Dashboard

Home Dashboard

Cards

- New Articles Today
- Active Sources
- New Sources
- Duplicates Prevented
- Story Clusters
- Archive Size

Graphs

- Collection Growth
- Articles By Topic
- Articles By Source
- Discovery Trend
- Source Reliability Trend

---

# Source Dashboard

Displays:

Total Sources

Sources By Type

Sources By Collection

Failed Sources

Inactive Sources

Last Crawl Times

---

# Archive Dashboard

Displays:

Archived Documents

Storage Usage

Retention Statistics

Oldest Document

Newest Document

Archived By Collection

---

# Discovery Dashboard

Displays:

Potential Sources

Approved Sources

Rejected Sources

Source Confidence

Discovery Trend

---

# User Interest Profile

Fields

topics

priority_weights

excluded_topics

preferred_sources

blocked_sources

relevance_threshold

---

# Recommendation Engine

Inputs

user_profile

collection_priority

source_trust_score

semantic_similarity

historical_interaction

Outputs

personal_feed

daily_digest

priority_alerts

---

# Future Enhancements

Agent-Based Discovery

Autonomous Source Exploration

Fact Cross Referencing

Relationship Mapping

Topic Forecasting

Natural Language Queries

Knowledge Graph

Multi-User Support

Mobile Dashboard

AI Generated Intelligence Briefings