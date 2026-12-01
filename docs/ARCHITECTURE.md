# Architecture Notes

The code separates inference (core), HTTP transport (api), configuration, and event persistence (storage). The included in-memory store is a development adapter, not durable production storage.

Recommended production evolution:
- Add SQLAlchemy models and Alembic migrations for cameras, assets, detections, tracks, zones, and events.
- Move long-running video inference to a task queue with object storage for media.
- Add API authentication, authorization, audit logs, rate limits, and signed media URLs.
- Add camera health monitoring, backpressure, bounded queues, and graceful shutdown.
- Add model registry/versioning, drift monitoring, and reproducible evaluation.
- Add alert policies with human acknowledgement and false-positive feedback.
