# Stage 2: Docker (Container engineer: Abdullah)

## 1. Summary

Stage 2 runs the Lab Booking app as two containers on one Docker network:

| Container | Image | Purpose |
| --- | --- | --- |
| db | postgres:16 | PostgreSQL database, data kept in the volume pgdata |
| web | lab-booking:1.0 | Flask app served by Gunicorn on port 5000 inside the container |

The app is reachable at http://localhost:8080 on the host. Port 80 is used by Nginx on the VM, so it is not used here.

## 2. Fixed names (do not change)

| Item | Value |
| --- | --- |
| Image | lab-booking:1.0 |
| Network | labnet |
| Volume | pgdata |
| Database container | db |
| App container | web |
| Host port | 8080 |
| Database user / name | appuser / appdb |

## 3. Files in this stage

| File | Purpose |
| --- | --- |
| docker/Dockerfile | Builds the lab-booking:1.0 image |
| docker/run-stage2.sh | Runs the whole stage in one command |
| .dockerignore | Keeps secrets, git data and the VM folder out of the image |
| docs/docker-setup.md | This guide |

## 4. Before you start

1. Docker is installed and works without sudo:
   ```
   docker --version
   docker run --rm hello-world
   ```
   If Docker is missing:
   ```
   sudo apt install -y docker.io
   sudo systemctl enable --now docker
   sudo usermod -aG docker $USER
   ```
   Then log out and back in.

2. Pull the two base images:
   ```
   docker pull python:3.12-slim
   docker pull postgres:16
   ```

3. Confirm the repository has these files: `app/app.py`, `app/requirements.txt`, `db/schema.sql`.

4. Have the database password ready. You type it when the script asks. Do not save it in any file.

## 5. Quick run (recommended)

From the repository root:

```
bash docker/run-stage2.sh
```

The script builds the image, creates the network and volume, starts the database, waits until the seed data is loaded, starts the app and checks the health endpoint. When it finishes it prints `OK: http://localhost:8080 is running`.

## 6. Manual run (to understand each step)

Set the password for this terminal session only:

```
read -s -p "DB password: " DB_PASSWORD; echo; export DB_PASSWORD
```

Build the image:

```
docker build -t lab-booking:1.0 -f docker/Dockerfile .
```

Create the network and volume:

```
docker network create labnet
docker volume create pgdata
```

Start the database. The schema runs automatically the first time, when the volume is empty:

```
docker run -d --name db --network labnet \
  -v pgdata:/var/lib/postgresql/data \
  -v "$PWD/db/schema.sql:/docker-entrypoint-initdb.d/schema.sql:ro" \
  -e POSTGRES_USER=appuser \
  -e POSTGRES_DB=appdb \
  -e POSTGRES_PASSWORD="$DB_PASSWORD" \
  postgres:16
```

Start the app (wait about 10 seconds for the database first):

```
docker run -d --name web --network labnet -p 8080:5000 \
  -e DB_HOST=db \
  -e DB_PORT=5432 \
  -e DB_NAME=appdb \
  -e DB_USER=appuser \
  -e DB_PASSWORD="$DB_PASSWORD" \
  lab-booking:1.0
```

If `web` stopped because the database was not ready, run `docker start web`.

## 7. Verify the stage

| Check | Command | Expected result |
| --- | --- | --- |
| Containers running | `docker ps` | db and web both show Up |
| Health | `curl http://localhost:8080/health` | ok |
| Booking page | open http://localhost:8080 | form and equipment list shown |
| Booking saved | make one booking, then open http://localhost:8080/bookings | the booking is listed |
| Duplicate rejected | submit the same equipment, date and time again | the message "This slot is already booked" |
| Data survives | `docker rm -f db`, then run the db command from section 6 again, then reload /bookings | the booking is still there |
| Replace the app | `docker rm -f web`, then run the web command again | bookings still listed |

## 8. Evidence (screenshots for the report)

Save them in the shared evidence folder with these names:

| File | Shows |
| --- | --- |
| stage2-docker-ps.png | output of `docker ps` |
| stage2-app-8080.png | the booking page at http://localhost:8080 |
| stage2-already-booked.png | the "already booked" message |
| stage2-volume-kept.png | the bookings list after `docker rm -f db` and restart |

## 9. Handoff to omnia (test H2)

Export the image:

```
docker save lab-booking:1.0 -o lab-booking-1.0.tar
```

Give the tar file to Amina using the shared drive or USB. She loads it with:

```
minikube image load lab-booking-1.0.tar
```

Check that the image has no password. The first command should print nothing:

```
docker run --rm lab-booking:1.0 env | grep -i password | grep -v DB_PASSWORD
docker history --no-trunc lab-booking:1.0 | grep -i "$DB_PASSWORD"
```

Give Amina the exact run command from section 6 (the web command), with the variables she needs: DB_HOST, DB_PASSWORD.

## 10. Measurements (Table 7, container column)

Repeat each measurement three times and use the average. Use the same idle conditions as the other stages (no bookings being made).

| Measure | Command |
| --- | --- |
| Time to start | `docker stop web`, then time `docker start web` until `curl -s http://localhost:8080/health` returns ok |
| Disk space | `docker image ls lab-booking:1.0` and `docker system df` |
| Memory when idle | `docker stats --no-stream` |
| Behaviour when stopped | `docker stop web`, then check with `docker ps`: it stays stopped unless a restart policy is set |
| Effort to run four copies | count the commands needed to start four app containers |

Send the numbers to Hadi for the report.

## 11. Git steps

Work on your own branch and open a pull request:

```
git checkout -b stage2-docker
git add docker/Dockerfile docker/run-stage2.sh .dockerignore docs/docker-setup.md
git grep -n "$DB_PASSWORD"
git commit -m "Stage 2: Dockerfile, run script and Docker setup guide"
git push -u origin stage2-docker
```

The `git grep` command must print nothing before you commit. Then open a pull request. Mahmoud reviews and merges it.

## 12. Checkpoint questions

**What is the difference between an image and a container?**
An image is a read-only template built from the Dockerfile. A container is a running or stopped instance of an image, with its own writable layer on top.

**Why does the database keep its data after the container is removed?**
The data lives in the volume pgdata, not in the container. Removing the db container does not remove the volume, so the new container reads the same data.

## 13. Troubleshooting

| Problem | Fix |
| --- | --- |
| `permission denied` on Docker | Run `sudo usermod -aG docker $USER`, then log out and back in |
| `web` exits on start | Run `docker logs web`. Usually the database is not ready yet: run `docker start web` |
| Port 8080 already in use | Stop the other program using 8080, or change the host port in the run command |
| Schema not loaded | The volume already had data. Remove it with `docker rm -f db && docker volume rm pgdata`, then start again (this deletes the bookings) |
| Health check fails | Run `docker logs web` and check the database container with `docker logs db` |
