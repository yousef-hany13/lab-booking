#!/usr/bin/env bash
set -euo pipefail
export MSYS_NO_PATHCONV=1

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
    -e POSTGRES_USER=appuser \
    -e POSTGRES_DB=appdb \
    -e POSTGRES_PASSWORD="$DB_PASSWORD" \
    postgres:16 >/dev/null
fi

echo "Waiting for the database to be ready..."
for _ in $(seq 1 60); do
  if docker exec db pg_isready -h 127.0.0.1 -U appuser -d appdb >/dev/null 2>&1; then
    break
  fi
  sleep 2
done

if ! docker exec db psql -U appuser -d appdb -tAc "SELECT to_regclass('public.bookings')" | grep -q bookings; then
  echo "Loading the schema..."
  docker exec -i db psql -U appuser -d appdb -v ON_ERROR_STOP=1 < db/schema.sql
fi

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
  if [ "$(curl -s -o /dev/null -w '%{http_code}' http://localhost:8080/bookings)" = "200" ]; then
    echo "OK: http://localhost:8080 is running and connected to the database"
    docker ps --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
    exit 0
  fi
  sleep 2
done

echo "FAILED: the app is not answering correctly. Run: docker logs web" >&2
echo "If the database password changed after the first run, see Troubleshooting in docs/docker-setup.md" >&2
exit 1
