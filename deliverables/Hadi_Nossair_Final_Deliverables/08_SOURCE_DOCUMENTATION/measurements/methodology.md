# LABBOOK — Measurement Methodology

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Measurement Coordination)  
**Purpose:** Define a clear, repeatable way to compare the four deployment models—Virtual Machine, Docker Containers, Kubernetes (Minikube), and Hybrid—using fair timing boundaries and separate resource layers.

---

## 1. Core Fairness Rules

1. **Same Health Check:** Every deployment exposes `GET /health`, which returns HTTP `200` with the exact body `ok`.
2. **Idle Conditions:** Measure memory and startup when no users, load tools, or builds are running. Wait at least **30 seconds** after startup before recording idle RAM.
3. **Three Independent Trials:** Run startup and recovery tests three times using the exact same command, then report each trial, the arithmetic mean, and the min–max range. Never mix results collected with different commands.
4. **Evidence Only:** Every numeric result must come from a real terminal log or screenshot. If a test cannot be run or no evidence exists, mark the cell `NOT AVAILABLE` and state why.
5. **Environment Notes:** Record the host OS, CPU/RAM, hypervisor or container runtime version, and database location with every test.

---

## 2. Startup Time Boundaries

Different platforms start in different ways. Record the exact start and stop events so results are never compared unfairly:

| Stage | Start Event | Primary Stop Event | Secondary Stop Event (Reported Separately) | Excluded One-Time Setup |
|---|---|---|---|---|
| **Stage 1: VM** | `sudo systemctl restart app` | First `curl -s http://localhost:5000/health` returning exact body `ok` | Optional: Nginx `:80/health` or full VM boot | OS install, `apt`, `venv`, `pip install`, `schema.sql` |
| **Stage 2: Docker** | `docker start web` (after `docker stop web`, with `db` running) | First `curl -s http://localhost:8080/health` returning exact body `ok` | Optional: `docker compose up -d` | `docker build`, `docker pull`, volume init |
| **Stage 3: Kubernetes** | `kubectl scale deployment/lab-booking --replicas=2` from `0` (after old pods terminate) | **Boundary A (Pod Ready):** Both Pods reach `condition=Ready` via `kubectl wait` | **Boundary B (External `/health`):** First exact `ok` via NodePort or a freshly opened `port-forward` | `minikube start`, `minikube image load`, Secret creation |
| **Stage 4: Hybrid** | `kubectl scale deployment/lab-booking --replicas=2` from `0` (with VM PostgreSQL running) | **Boundary A (Pod Ready):** Both Pods reach `condition=Ready` | **Boundary B (External `/health`):** First exact `ok` via NodePort or fresh `port-forward` | VM setup, `minikube start`, `minikube image load` |

*Why `kubectl port-forward` must be opened fresh:* `kubectl port-forward svc/lab-booking-svc 8081:5000` attaches to one backing Pod. When that Pod stops or is deleted, the tunnel breaks. Polling an existing tunnel during a restart or Pod deletion will hang.

*Why Stage 1's `0.37 s` capture (`EV-S1-02`) is excluded:* It ran `systemctl start` (not `restart`), checked `curl` exit code (`>/dev/null`) without checking body `= "ok"` (so even HTTP `500` passes), and ran only once.

### Reference Startup Commands (3 Trials)

- **Stage 1 (VM):**
  ```bash
  for i in 1 2 3; do
    start=$(date +%s.%N)
    sudo systemctl restart app
    until [ "$(curl -s http://localhost:5000/health)" = "ok" ]; do sleep 0.1; done
    end=$(date +%s.%N)
    echo "VM run $i: $(awk "BEGIN{printf \"%.2f\", $end-$start}") s"
  done
  ```
- **Stage 2 (Docker):**
  ```bash
  for i in 1 2 3; do
    docker stop web >/dev/null
    start=$(date +%s.%N)
    docker start web >/dev/null
    until [ "$(curl -s http://localhost:8080/health)" = "ok" ]; do sleep 0.1; done
    end=$(date +%s.%N)
    echo "Docker run $i: $(awk "BEGIN{printf \"%.2f\", $end-$start}") s"
  done
  ```
- **Stage 3 (Kubernetes) & Stage 4 (Hybrid):**
  ```bash
  for i in 1 2 3; do
    kubectl scale deployment/lab-booking --replicas=0 >/dev/null
    kubectl wait --for=delete pod -l app=lab-booking --timeout=60s >/dev/null
    start=$(date +%s.%N)
    kubectl scale deployment/lab-booking --replicas=2 >/dev/null
    kubectl wait --for=condition=Ready pod -l app=lab-booking --timeout=120s >/dev/null
    t_ready=$(date +%s.%N)
    kubectl port-forward svc/lab-booking-svc 18081:5000 >/dev/null 2>&1 &
    PF_PID=$!
    until [ "$(curl -s http://127.0.0.1:18081/health)" = "ok" ]; do sleep 0.1; done
    t_http=$(date +%s.%N)
    kill $PF_PID 2>/dev/null || true
    echo "Run $i | Pod Ready: $(awk "BEGIN{printf \"%.2f\", $t_ready-$start}") s | /health: $(awk "BEGIN{printf \"%.2f\", $t_http-$start}") s"
  done
  ```

---

## 3. Three-Layer Memory (RAM) & Non-Overlapping Disk Rules

Never mix application usage with full operating-system or cluster overhead, and never count shared images twice.

| Layer | Stage 1: VM | Stage 2: Docker | Stage 3: Kubernetes | Stage 4: Hybrid |
|---|---|---|---|---|
| **Application Layer** | `systemctl status app` (`MiB`); `du -sh ~/project/app` | `docker stats --no-stream web`; `lab-booking:1.0` image | `kubectl top pods` *(enable `metrics-server`, or `crictl stats`)*; app image | `kubectl top pods` / `crictl stats`; app image |
| **Database Layer** | `systemctl status postgresql`; `du -sh /var/lib/postgresql` | `docker stats --no-stream db`; `postgres:16` + `pgdata` | Shared Stage 2 `db` container *(do not double-count disk)* | VM `systemctl status postgresql`; `du -sh /var/lib/postgresql` |
| **Platform / Host Layer** | Full VM `free -h` and `df -h /` | Docker writable layers & volumes (`docker system df -v`) | `docker stats minikube`; cluster storage | Minikube node + VM OS (`free -h`, `df -h /`) listed separately |

---

## 4. Fault Recovery, Persistence & Four-Copy Scaling

- **Instrumented Recovery Time:** Never use `kubectl get pods` `AGE` values (such as `16s`) as recovery time. On the VM, record `OLD_PID`, kill it with `kill -9`, and wait until `MainPID` changes **and** `/health` returns `ok`. On Kubernetes/Hybrid, wait explicitly for the deleted Pod to disappear (`kubectl wait --for=delete`) and for both Pods to report `Ready=True`, then verify `/health` over a fresh tunnel (do not rely on `kubectl rollout status`, which can exit early on Pod deletion).
- **Database Persistence:** Verify that a saved booking still appears in `/bookings` (and VM `psql` in Stage 4) after restarting PostgreSQL (Stage 1), removing and recreating the `db` container with `pgdata` (Stage 2), or deleting a Pod (Stages 3–4).
- **Effort for Four Copies:** Count the exact commands and manual config edits needed to run four load-balanced instances behind one entry point.
- **Units & Precision:** Time in `s` (`2` decimal places), service/container RAM in `MiB`/`MB` (`1` decimal place), VM/node RAM and OS disk in `GiB`, image/volume disk in `MB`, and scaling effort as an exact command count.
