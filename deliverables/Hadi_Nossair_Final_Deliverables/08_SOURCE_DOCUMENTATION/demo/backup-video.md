# LABBOOK — Three-Minute Backup Demonstration Video Plan

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Demonstration Coordinator)  
**Target Duration:** **`3:00`** (strictly `2:45 – 3:15`)  
**Target Video File:** `deliverables/LABBOOK_Backup_Demo.mp4` *(stored externally via shareable link — never commit large video binaries to Git)*

---

## 1. Current Status & Why No `.mp4` File Was Exported Here

- **Recording Status:** **Not available** on this documentation workstation.
- **Exact Reason:** Read-only checks confirmed that Docker Desktop's engine is stopped and Minikube, VirtualBox, and VMware are not installed on this machine. Per academic integrity rules, **no synthetic or simulated screen recording was fabricated** to stand in for live execution.
- **Shareable Video Link:** To be added after genuine live recording is completed (`1080p`, `30 fps`, terminal font `≥ 15pt`, zero visible passwords).

---

## 2. Exact Three-Minute Shot List (`0:00 – 3:00`)

| Segment | Time | Length | On-Screen Visuals to Record | Fallback Capture |
|---|---|---:|---|---|
| **1. Intro** | `0:00 – 0:20` | `20s` | Slide 1 (`01-labbook-hero.png`) → Slide 4 (`07-four-deployment-models.png`, labeled Conceptual Illustration). | Slides 1 & 4 |
| **2. Stage 1 — VM** | `0:20 – 0:55` | `35s` | VM terminal `systemctl status app nginx postgresql` (`active`) → host browser booking + duplicate rejection at `http://<VM-IP>`. | `EV-S1-03`, `EV-S1-01` |
| **3. Stage 2 — Docker** | `0:55 – 1:30` | `35s` | Terminal `docker ps` + `curl localhost:8080/health` (`ok`) → browser at `localhost:8080` showing booking & duplicate rejection. | `EV-S2-02`, `EV-S2-04`, `EV-S2-01` |
| **4. Stage 3 — Kubernetes** | `1:30 – 2:10` | `40s` | Terminal `kubectl get pods,svc` (`2/2 Running`) → `kubectl delete pod <NAME>` showing replacement → `kubectl scale deployment lab-booking --replicas=4`. | `EV-S3-01` |
| **5. Stage 4 — Hybrid** | `2:10 – 2:45` | `35s` | Terminal `kubectl get configmap lab-config -o yaml` (VM IP) → browser booking at `localhost:8081` → VM `psql` confirming saved row. | `EV-S4-02`, `EV-S4-03`, `EV-S4-04` |
| **6. Closing Table 7** | `2:45 – 3:00` | `15s` | Slide 9 (Independent Table 7 + verified Stage 2 chart) → Slide 17 (`12-engineering-future.png`). | Slides 9 & 17 |

*Editing Integrity Rule:* Keep live Pod deletion and database checks unedited. If a Kubernetes readiness wait exceeds `15s`, show an explicit `2× speed` overlay rather than cutting the output. Hide `.env`, `vm/app.service`, and `docs/vm-setup.md` lines 119–121 before recording.

---

## 3. Complete Three-Minute Narration Script (~400 Words at ~135 WPM)

- **`[0:00 – 0:20] Intro`:** *"Welcome to LabBook — One Service, Four Ways, our CET322 Cloud Computing project. LabBook is a Flask and PostgreSQL booking service that blocks overlapping lab reservations with a database unique index. In three minutes, we show how it runs on a Virtual Machine, Docker Containers, Kubernetes, and a Hybrid architecture."*
- **`[0:20 – 0:55] Stage 1 — VM`:** *"In Stage 1, PostgreSQL, Gunicorn under `systemd`, and Nginx run inside one Linux Virtual Machine. Here `app.service` is active and uses `57.5 MiB` of memory inside a `1.3 GiB` VM, while `Restart=always` recovers the app automatically if Gunicorn stops. In the browser, valid bookings save and duplicate slots are blocked."*
- **`[0:55 – 1:30] Stage 2 — Docker`:** *"In Stage 2, the service runs as two isolated containers on bridge network `labnet`: `web` using `lab-booking:1.0` on Python 3.12, and `db` using PostgreSQL 16 with named volume `pgdata`. `docker ps` confirms both containers are up, `/health` returns `ok`, and duplicate reservations are rejected. Across three verified trials, container warm start averaged `1.69` seconds."*
- **`[1:30 – 2:10] Stage 3 — Kubernetes`:** *"In Stage 3, Kubernetes runs the container image in Minikube as two replicas behind `lab-booking-svc`, using a `ConfigMap`, an imperative `Secret`, and an HTTP readiness probe. Deleting a Pod triggers automatic ReplicaSet replacement, and a single `kubectl scale` command expands the service from two replicas to four."*
- **`[2:10 – 2:45] Stage 4 — Hybrid`:** *"In Stage 4, stateless Flask Pods stay in Kubernetes while the stateful PostgreSQL database moves to the external Virtual Machine. Updating `DB_HOST` in `lab-config` connects the Pods to the VM without rebuilding the image. Bookings created in the browser write directly to the VM database and stay isolated from Pod restarts."*
- **`[2:45 – 3:00] Closing`:** *"Finally, Table 7 compares verified measurements, configuration facts, and clear resource layers while openly noting which live metrics remain unavailable. Thank you."*
