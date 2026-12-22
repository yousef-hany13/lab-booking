# LABBOOK — Master Evidence & Visual Asset Index

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Demonstration, and Measurement Coordination)  
**Integrity Rule:** All original screenshots remain untouched at their original repository paths. Every entry describes only what is directly visible in the file. Real execution captures (Tier A) and conceptual illustrations (Tier B) are always separated.

---

## Evidence Classification Labels

- **Verified Execution:** Real runtime screenshot or terminal capture directly proving the stated behavior or metric.
- **Partially Verified:** Proves part of a requirement (for example, some resource layers or qualitative behavior), with missing pieces explicitly noted.
- **Configuration Verified:** Proven from committed config files, Dockerfiles, scripts, or manifests rather than a runtime screenshot.
- **Conceptual Illustration:** Editorial artwork in `docs/assets/images/` used strictly for explanation and layout—never deployment proof.
- **Not Available (Evidence Gap):** Required runtime capture does not exist in the repository and cannot be collected on this workstation.
- **Invalid Evidence:** Existing capture uses an unsupported measurement method and is excluded from standardized benchmarks.

---

## Tier A — Original Project Evidence (14 Files + Verified OCI Archive)

### Stage 1 — Virtual Machine (`docs/`)

| Evidence ID | Exact Repository Path | Classification | What Is Directly Visible | Limitations & Gaps |
|---|---|---|---|---|
| `EV-S1-01` | `docs/image.png` | **Verified Execution** | Host browser at `192.168.92.128/bookings` showing 4 bookings on the v1 plain HTML interface (`Lab Bench 1` and `3D Printer` ×3). | Shows the bookings list only. Does not prove Nginx status, duplicate rejection, or database survival across restarts. |
| `EV-S1-02` | `docs/image-2.png` | **Partially Verified** *(Startup: **Invalid Evidence**)* | Kali terminal showing `free -h` (`1.3Gi` used / `7.7Gi` total), `df -h` (`/dev/sda1`: `23G` / `38G`, `65%`), `systemctl stop app`, timed `systemctl start app` (`real 0.37s`), and `sudo pkill -f gunicorn`. | RAM and disk readings are verified. The `0.37 s` run is **invalid** for standardized 3-trial startup because it used `start` instead of `restart`, checked `curl` exit code without verifying body `= "ok"`, and ran once. Also mislabelled as *"Nginx default page"* in `docs/vm-setup.md`. |
| `EV-S1-03` | `docs/image-3.png` | **Verified Execution** *(Process Recovery & App RAM)* | Kali terminal showing `systemctl status app`: `active (running)`, `Main PID: 5244 (gunicorn)`, `Memory: 57.5M (peak: 57.7M)`, `CPU: 519ms`, and log lines confirming `systemd` restarted `app.service`. | Proves process self-healing and `app.service` memory only. Does **not** prove database persistence or `nginx` status. |

*Forensic Git Note:* `docs/image-1.png`, `docs/image-4.png`, and `docs/image-5.png` were added in commit `61188ba` (`2026-11-24`) and deleted in `ce48129` (`2026-11-25`). Read-only inspection of commit `61188ba` confirmed `image-1.png` was an earlier crop of `image-3.png`, and `image-4.png`/`image-5.png` were duplicate crops of `image.png`—no hidden measurements or duplicate-rejection screenshots exist in Git history.

---

### Stage 2 — Docker Containers (`docs/stage2/` & `lab-booking-1.0.tar`)

| Evidence ID | Exact Repository Path | Classification | What Is Directly Visible | Limitations & Gaps |
|---|---|---|---|---|
| `EV-S2-01` | `docs/stage2/Screenshot 2026-12-06 205210.png` | **Verified Execution** *(Startup & Image Sizes)* | 3-trial loop (`docker stop web` → `docker start web` → `curl /health == "ok"`): `1.71893 s`, `1.6255 s`, `1.71437 s` (mean **`1.69 s`**, range `0.09 s`). Also shows `docker image ls`: `lab-booking:1.0` = `204MB`, `postgres:16` = `667MB` (combined **`871MB`**). | Does not include `docker stats --no-stream` (idle RAM) or `docker system df -v` (volumes and writable layers). |
| `EV-S2-02` | `docs/stage2/docker_ps.png.png` | **Verified Execution** | `docker ps` showing `web` (`lab-booking:1.0`, `8080->5000/tcp`) and `db` (`postgres:16`, `5432/tcp`) both `Up`. | Double `.png.png` extension preserved untouched. |
| `EV-S2-03` | `docs/stage2/booking.png.png` | **Partially Verified** | Browser at `localhost:8080/bookings` showing 1 booking (`3D Printer`, `abdallah`, `2027-12-20`, `09:00-11:00`) on the v1 UI. | Proves booking display, but alone does not prove survival across `docker rm -f db`. |
| `EV-S2-04` | `docs/stage2/error.png.png` | **Verified Execution** | Browser at `localhost:8080/?error=This%20slot%20is%20already%20booked` showing the v1 form and red rejection banner. | Directly verifies duplicate-slot conflict rejection. |
| `EV-ARC-01` | `lab-booking-1.0.tar` *(OCI archive)* | **Configuration Verified** | Exported Docker image created `2026-12-10T17:17:47Z`, `amd64 linux`, **`Python 3.12.16`**, user `labuser`, `gunicorn -w 2 -b 0.0.0.0:5000 app:app`. Compressed archive = `50.09 MB`; uncompressed layers = `142.80 MB`. Contains v2 `app/app.py` (`13,244 B`, 5 slots `08:00–18:00`, RBAC & JSON API). | Confirms exact v2 code and runtime inside the exported archive (built 4 days after `EV-S2-01`). |

---

### Stage 3 — Kubernetes / Minikube (`docs/stage 3/`)

| Evidence ID | Exact Repository Path | Classification | What Is Directly Visible | Limitations & Gaps |
|---|---|---|---|---|
| `EV-S3-01` | `docs/stage 3/Screenshot 2026-12-12 000156.png` | **Verified Execution** *(Pods, Secret, Self-Healing, 1-Command Scaling)* | Consolidated Git Bash output: 2 Pods `1/1 Running`; `kubectl port-forward svc/lab-booking-svc 8081:5000`; `DB_PASSWORD` Secret check (`1`); `kubectl delete pod` → replacement Pod `r7l6v` created (`0/1` at `10s`, later `1/1 Running`); `kubectl scale --replicas=4` → 4 Pods `1/1 Running`; scale back to `2`. | Folder space preserved untouched. Missing: browser capture at `localhost:8081`, `kubectl get svc`, DB reachability check, and timed startup/RAM/disk/recovery data. (`AGE 10s` is not recovery duration.) |

---

### Stage 4 — Hybrid Deployment (`hybrid/`)

| Evidence ID | Exact Repository Path | Classification | What Is Directly Visible | Limitations & Gaps |
|---|---|---|---|---|
| `EV-S4-01` | `hybrid/architecture-diagram.png` | **Configuration Verified** *(Design Diagram)* | Draw.io diagram showing Browser → Minikube (`lab-booking-svc`, 2 Pods, `ConfigMap`, `Secret`) → Ubuntu VM (`192.168.119.144`, PostgreSQL `:5432`). | Captured inside the Draw.io editor window; shows IP `192.168.119.144` while YAML sets `192.168.92.128`. |
| `EV-S4-02` | `hybrid/screenshots/pods-running.png` | **Verified Execution** | PowerShell output of `kubectl get pods` (2 Pods `1/1 Running`) and `kubectl get configmap lab-config -o yaml` showing `DB_HOST: 192.168.119.144`. | Does not include `kubectl get svc` in the same frame. |
| `EV-S4-03` | `hybrid/screenshots/hybrid-booking.png` | **Verified Execution** | Browser at `localhost:8081` displaying the v1.5 styled teal LabBook grid (4 equipment, 3 slots, `Lab Bench 2` marked `Booked`). | Confirms v1.5 UI (matches `stage4-hybrid` branch, distinct from v1 and v2). |
| `EV-S4-04` | `hybrid/screenshots/hybrid-bookings-list.png` | **Verified Execution** | Browser at `localhost:8081/bookings` displaying 2 bookings by `mahmoud`. | No VM-side `psql` query capture included. |
| `EV-S4-05` | `hybrid/screenshots/self-healing-persistence.png` | **Partially Verified** *(Timing: **Invalid Evidence**)* | PowerShell output of `kubectl delete pod ...-42rxs` followed by `kubectl get pods` showing replacement Pod `rl79z` at `1/1 Running` (`AGE 16s`). | Proves Pod replacement qualitatively. `AGE 16s` is **invalid** as a timed recovery metric, and the capture does not show bookings surviving afterward. |
| `EV-S4-06` | `hybrid/screenshots/scaling-4-replicas.png` | **Partially Verified** *(Command Count: **Verified Execution**)* | PowerShell output of `kubectl scale deployment lab-booking --replicas=4` showing 4 Pods (`2× 1/1 Running`, `2× 0/1 Running` at `3s`). | Proves 1-command scaling; captured at `3s` before the 2 new Pods finished `readinessProbe`. |

---

## Tier B — Conceptual Editorial Illustrations (`docs/assets/images/` — 12 of 12 Complete)

All 12 files (`1344 × 756`, 16:9 PNG) are **Conceptual Illustrations** used strictly for report and slide framing—never as execution evidence.

| Asset ID | Exact Repository Path | Size | Primary Usage |
|---|---|---|---|
| `AST-01` | `docs/assets/images/01-labbook-hero.png` | 1.51 MB | Report Page 1 (`Figure 1`); Slide 1 |
| `AST-02` | `docs/assets/images/02-laboratory-environment.png` | 1.73 MB | Slide 2 (Why Deployment Choices Matter) |
| `AST-03` | `docs/assets/images/03-virtual-machine.png` | 1.18 MB | Supplementary Stage 1 Reference & Asset Gallery |
| `AST-04` | `docs/assets/images/04-docker-containers.png` | 1.27 MB | Supplementary Stage 2 Reference & Asset Gallery |
| `AST-05` | `docs/assets/images/05-kubernetes-cluster.png` | 1.19 MB | Report Page 4 (`Figure 6`) |
| `AST-06` | `docs/assets/images/06-hybrid-deployment.png` | 1.28 MB | Report Page 5 (`Figure 8`) |
| `AST-07` | `docs/assets/images/07-four-deployment-models.png` | 1.09 MB | Report Page 2 (`Figure 2`); Slide 4 |
| `AST-08` | `docs/assets/images/08-performance-analytics.png` | 1.13 MB | Report Page 6 (`Figure 11`); Slide 14 |
| `AST-09` | `docs/assets/images/09-system-network.png` | 1.39 MB | Supplementary Architecture Reference & Asset Gallery |
| `AST-10` | `docs/assets/images/10-self-healing.png` | 1.44 MB | Report Page 7 (`Figure 12`); Slide 16 |
| `AST-11` | `docs/assets/images/11-scalability.png` | 1.52 MB | Report Page 7 (`Figure 13`); Slide 16 |
| `AST-12` | `docs/assets/images/12-engineering-future.png` | 1.65 MB | Report Page 8 (`Figure 14`); Slide 17 |
