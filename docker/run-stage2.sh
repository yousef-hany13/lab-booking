#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

read -r -s -p "Database password: " DB_PASSWORD
echo
export DB_PASSWORD

docker build -t lab-booking:1.0 -f docker/Dockerfile .

docker network inspect labnet >/dev/null 2>&1 || docker network create labnet
docker volume inspect pgdata >/dev/null 2>&1 || docker volume create pgdata

if docker ps -a --format '{{.Names}}' | grep -qx db; then
  docker start db >/dev/null
else
  docker run -d --name db --network labnet \
    -v pgdata:/var/lib/postgresql/data \
    -v "$ROOT/db/schema.sql:/docker-entrypoint-initdb.d/schema.sql:ro" \
    -e POSTGRES_USER=appuser \
    -e POSTGRES_DB=appdb \
    -e POSTGRES_PASSWORD="$DB_PASSWORD" \
    postgres:16 >/dev/null
fi

echo "Waiting for the database to be ready..."
for _ in $(seq 1 60); do
  if docker exec db psql -U appuser -d appdb -tAc "SELECT count(*) FROM equipment" 2>/dev/null | grep -qx 4; then
    break
  fi
  sleep 2
done

docker rm -f web >/dev/null 2>&1 || true
docker run -d --name web --network labnet -p 8080:5000 \
  -e DB_HOST=db \
  -e DB_PORT=5432 \
  -e DB_NAME=appdb \
  -e DB_USER=appuser \
  -e DB_PASSWORD="$DB_PASSWORD" \
  lab-booking:1.0 >/dev/null

echo "Checking the app..."
for _ in $(seq 1 30); do
  if [ "$(curl -s http://localhost:8080/health)" = "ok" ]; then
    echo "OK: http://localhost:8080 is running"
    docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
    exit 0
  fi
  sleep 2
done

echo "The app did not answer on port 8080. Run: docker logs web" >&2
exit 1 
