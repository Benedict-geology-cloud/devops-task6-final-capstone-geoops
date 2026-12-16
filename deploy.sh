#!/bin/bash
git pull origin main
pytest -v --cov=app
docker build -t geoops:latest .
docker-compose down
docker-compose up -d
sleep 5
curl -f http://localhost:5000/health
echo "GeoOps deployed successfully!"
