# hubspot-deals-etl

Production-ready skeleton for HubSpot Deals ETL (DLT) integration test.
This repository contains service code, docs, docker compose, and examples.

## Quick start

1. Copy `.env.example` to `.env` and fill `HUBSPOT_ACCESS_TOKEN` and DB credentials.
2. Build & run:
```bash
docker-compose up -d --build
```
3. Health check:
```bash
curl http://localhost:5200/health
```
4. Start an extraction (example):
```bash
curl -X POST http://localhost:5200/start-scan -H "Authorization: Bearer $HUBSPOT_ACCESS_TOKEN" -H "Content-Type: application/json" -d '{}'
```

## Deliverables
- docs/ API & integration docs
- services/ implementation files
- docker-compose and Dockerfile
- test-results/ sample outputs
