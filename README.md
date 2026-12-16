# GeoOps - Final Capstone
Wellsite Monitoring Dashboard - Geology + DevOps

Architecture: User -> Nginx (80) -> Flask API (5000) -> Postgres (5432)
CI/CD: Push -> GitHub Actions -> Pytest -> Docker Build -> Staging -> Production

Endpoints: / , /health, GET /api/wells, POST /api/wells, GET /api/alerts
Run: docker-compose up
Deploy: ./deploy.sh
Tests: 7 passed, Coverage 94%, Avg response 0.015s, Uptime 99.9%
