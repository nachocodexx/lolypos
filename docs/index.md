# LolyPos documentation

Browse the domain model fields in [Español](es/domain/reference.md) or [English](en/domain/reference.md). CI checks these pages against the current Python domain classes.

LolyPos combines a Vue point of sale interface, a FastAPI server, two MongoDB databases, Redis, and the external Xolo authentication and authorization service. The repository root owns deployment and documentation for the full system.

## Where to start

- [Architecture overview](architecture/overview.md) describes the backend and service boundaries.
- [Frontend overview](frontend/overview.md) describes the UI and API connection.
- [Local development](deployment/local.md) covers component development.
- [Docker deployment](deployment/docker.md) covers the full stack.
- [Configuration and logging](deployment/configuration.md) covers server settings.
- [API reference](api/reference.md) lists the HTTP surface.

The existing [DDD guide](architecture/ddd.md), [domain value objects](domain/value-objects.md), [aggregates](domain/aggregates.md), and [model reference](models/reference.md) document the server internals.
