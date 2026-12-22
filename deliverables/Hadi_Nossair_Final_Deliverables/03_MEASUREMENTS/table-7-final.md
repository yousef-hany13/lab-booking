# LABBOOK — Table 7 Final Comparison (Hadi-Owned Deliverable)

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Measurement Coordination, and Demonstration)  
**Protected-File Note:** The original `docs/measurements.md` file is protected and remains untouched. This file provides the complete, evidence-checked Table 7 deliverable derived strictly from repository evidence, configuration files, and archive inspection.

---

## Status Classification Key

- **VERIFIED:** Directly proven by execution screenshots or runtime output using a valid measurement method.
- **VERIFIED WITH LIMITATION:** Directly proven for some layers, behaviors, or configurations, with the exact missing part stated clearly.
- **NOT APPLICABLE:** Does not apply to that deployment model.
- **NOT AVAILABLE:** Required runtime evidence does not exist in the repository and cannot be measured safely on this workstation (Docker Desktop engine is stopped; Minikube, VirtualBox, and VMware are not installed).

---

## Table 7 — Comparison of the Four Deployment Models

| Metric | Stage 1: Virtual Machine | Stage 2: Docker Containers | Stage 3: Kubernetes (Minikube) | Stage 4: Hybrid (K8s + VM DB) |
|---|---|---|---|---|
| **Startup Time** *(3-trial average)* | **NOT AVAILABLE** *(Single `0.37 s` run in `EV-S1-02` is invalid for standardized comparison — see notes.)* | **VERIFIED:** **`1.69 s`** mean (`1.72`, `1.63`, `1.71 s`; range `0.09 s`) — `docker start web → /health == ok` (`EV-S2-01`) | **NOT AVAILABLE** *(No timed `0 → 2` trials in repo; Minikube unavailable locally.)* | **NOT AVAILABLE** *(No timed `0 → 2` trials in repo; Minikube and VM unavailable locally.)* |
| **Idle Memory (RAM)** *(App / DB / Platform)* | **VERIFIED WITH LIMITATION:** App `app.service` = **`57.5 MiB`** (`peak 57.7M`, `EV-S1-03`); VM total = **`1.3 GiB` / `7.7 GiB`** (`EV-S1-02`). PostgreSQL memory not available. | **NOT AVAILABLE** *(No `docker stats --no-stream` output in repo; Docker engine stopped locally.)* | **NOT AVAILABLE** *(No pod or node memory output; `--memory=3000` in setup guide is an allocation cap, not measured usage.)* | **NOT AVAILABLE** *(No pod or host memory output; `--memory=1800` is a cap, and Stage 1 Kali RAM cannot be assumed for Stage 4 Ubuntu VM.)* |
| **Disk Footprint** *(Itemized layers)* | **VERIFIED WITH LIMITATION:** Guest root filesystem = **`23 GiB`** of `38 GiB` (`65%`, `EV-S1-02`). Separate app and PostgreSQL directory sizes not available. | **VERIFIED WITH LIMITATION:** Images = `204 MB` app + `667 MB` DB = **`871 MB`** (`EV-S2-01`); exported v2 tar = `50.09 MB` (`142.80 MB` uncompressed layers). Volume and writable layer sizes (`docker system df -v`) not available. | **VERIFIED WITH LIMITATION:** Reuses `lab-booking:1.0` (`50.09 MB` tar / `142.80 MB` uncompressed; `204 MB` in `EV-S2-01`) and shared Stage 2 `postgres:16` (not double-counted). Minikube node storage not available. | **VERIFIED WITH LIMITATION:** Reuses `lab-booking:1.0` (`50.09 MB` tar / `142.80 MB` uncompressed). Minikube cluster disk and Stage 4 VM (`192.168.119.144`) disk sizes not available. |
| **Behavior When Stopped & Recovery** | **VERIFIED WITH LIMITATION:** `systemd` (`Restart=always`) automatically restarts Gunicorn (`vm/app.service`, `EV-S1-03`). Timed recovery duration not available. | **VERIFIED WITH LIMITATION:** Config verified — no restart policy is set (`docker/run-stage2.sh`, `docker-compose.yml`, commit `8f8a927`), so stopped containers stay exited. Runtime stop screenshot not available. | **VERIFIED WITH LIMITATION:** ReplicaSet automatically creates a replacement Pod after deletion (`EV-S3-01`). Timed recovery duration not available (`AGE 10s` is not recovery time). | **VERIFIED WITH LIMITATION:** ReplicaSet automatically creates a replacement Pod after deletion (`EV-S4-05`). Timed recovery duration not available (`AGE 16s` is pod age, not recovery time). |
| **Database Persistence** *(Survives restart)* | **NOT AVAILABLE** *(No before-and-after capture across a PostgreSQL or VM reboot; `systemd` app restart is not database persistence.)* | **VERIFIED WITH LIMITATION:** Config verified — `db` mounts named volume `pgdata:/var/lib/postgresql/data` (`docker-compose.yml`, `docker/run-stage2.sh`), and `EV-S2-03` displays a booking. Runtime survival proof after `docker rm -f db` not available. | **NOT AVAILABLE** *(No browser or database read capture before and after Pod deletion in `EV-S3-01`.)* | **NOT AVAILABLE** *(`EV-S4-04` and `EV-S4-05` are separate captures with no post-deletion `/bookings` reload or VM `psql` check.)* |
| **Effort to Run 4 Copies** *(Commands & edits)* | **VERIFIED WITH LIMITATION:** Config analysis of `vm/app.service` and `vm/nginx-app.conf` shows single-port (`5000`) wiring. Running 4 load-balanced copies requires manual unit duplication, an Nginx `upstream` edit, and `≥ 7` commands (not runtime-executed). | **VERIFIED WITH LIMITATION:** Config analysis of `docker/run-stage2.sh` and `docker-compose.yml` shows fixed host port `8080:5000`. Running 4 copies requires 4 separate `docker run` commands on distinct ports (or adding a reverse proxy + `≥ 5` commands; not runtime-executed). | **VERIFIED:** **`1` command** — `kubectl scale deployment lab-booking --replicas=4`, with all 4 Pods reaching `1/1 Running` (`EV-S3-01`). | **VERIFIED WITH LIMITATION:** **`1` command** — `kubectl scale deployment lab-booking --replicas=4` (`EV-S4-06`; captured at `3s` with `2/4 Ready` before readiness checks finished). |

---

## Summary of Table 7 Cell Outcomes (24 Total Cells)

- **VERIFIED:** `2` cells (Stage 2 Startup Time; Stage 3 Effort for 4 Copies).
- **VERIFIED WITH LIMITATION:** `13` cells (partial layers, qualitative runtime proofs, or verified configuration analyses).
- **NOT AVAILABLE:** `9` cells (missing live runtime data that cannot be measured on this workstation).
- **NOT APPLICABLE:** `0` cells (all six metrics apply to all four deployment models).

Detailed source references, invalid-measurement exclusions, and local workstation runtime checks are documented in `docs/measurements/table-7-evidence-notes.md` and `docs/measurements/table-7-final.csv`.
