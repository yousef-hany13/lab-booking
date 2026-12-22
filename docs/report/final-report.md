# LABBOOK — ONE SERVICE. FOUR WAYS.
## Technical Report — CET322 Introduction to Cloud Computing

**Repository:** `https://github.com/yousef-hany13/lab-booking`  
**Documentation Coordinator:** Hadi Nossair (Documentation, Measurement Coordination, and Demonstration)  
**Evidence Basis:** Repository source files, Git commit history, original execution screenshots (`EV-S1-01`–`EV-S4-06`), and OCI archive inspection (`EV-ARC-01`). All unavailable runtime tests are labeled `Not available` and explained honestly in Section 6.

---

## Page 1 — Abstract & Project Objectives

- **Figure 1 `[Conceptual Illustration — AST-01]`:** `docs/assets/images/01-labbook-hero.png` — *Editorial cover showing university laboratory equipment alongside abstract cloud networking (illustrative framing only, not execution proof).*

### Abstract
University engineering labs share benches, oscilloscopes, and 3D printers among many students. When two students reserve the same item at the same time, lab work is delayed. **LabBook** is a web application built with Python Flask and PostgreSQL that prevents overlapping bookings. It also serves as a practical Cloud Computing study by deploying the service in four ways: a **Virtual Machine (Stage 1)**, **Docker Containers (Stage 2)**, **Kubernetes on Minikube (Stage 3)**, and a **Hybrid setup (Stage 4)** that runs the web app in Kubernetes while keeping the database on a VM.

This report documents the system architecture, reviews the verified evidence from each deployment stage, presents a fair comparison framework (Table 7) that separates application, database, and host resources, and records real technical issues solved during the project. Because some runtime metrics cannot be collected without live external environments, this report reports only verified measurements and states all evidence limits clearly.

### Project Objectives
1. **Prevent Booking Conflicts:** Block double-booking at the database level so concurrent users cannot claim the same slot.
2. **Compare Four Deployment Models:** Deploy the booking service on a VM, Docker, Kubernetes, and a Hybrid architecture.
3. **Measure Fairly:** Compare startup time, idle memory, disk footprint, fault recovery, persistence, and four-copy scaling effort using consistent rules.
4. **Maintain Honest Reporting:** Keep real execution screenshots separate from conceptual illustrations and never fill missing measurements with estimates.

---

## Page 2 — 1. System Architecture & Four Deployment Models

- **Figure 2 `[Conceptual Illustration — AST-07]`:** `docs/assets/images/07-four-deployment-models.png` — *Side-by-side conceptual view of the four deployment models: VM, Docker, Kubernetes, and Hybrid (illustrative only).*

### 1.1 How the Service Works
LabBook uses a two-tier design. The web tier runs Python Flask behind Gunicorn (two worker processes on port `5000`). The data tier uses PostgreSQL (`appdb`, user `appuser`). To stop two users from booking the same resource at the same time, `db/schema.sql` defines a partial unique index:

```sql
CREATE UNIQUE INDEX one_booking_per_slot
  ON bookings (resource_id, slot_date, slot_time)
  WHERE status = 'confirmed';
```

Because PostgreSQL enforces this rule atomically, double-booking is blocked even when multiple Gunicorn workers or Kubernetes replicas run at once. Cancelling a booking changes its status and immediately frees the slot. The web app also exposes `GET /health` (returning HTTP `200` and `ok`) for automated readiness checks.

### 1.2 Portability vs. Application Version Evolution
The project shows an important difference between **architectural portability** and **how the code changed during development**:
- **Architectural Portability:** Database host, credentials, and app secrets (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `ADMIN_PASSWORD`, `SECRET_KEY`) are passed as environment variables. Once packaged into the `lab-booking:1.0` container image, the app moves across Docker, Kubernetes, and Hybrid deployments by changing configuration values only.
- **Historical Version Evolution (`PRB-INT-02`):** The four stages did not all run identical code. Repository files and screenshots show three versions:
  - **v1:** Plain HTML pages, 4 equipment items, 3 daily time slots (seen in Stage 1 and Stage 2 screenshots).
  - **v1.5:** Styled teal interface, 4 equipment items, 3 slots, no login (seen in Stage 4 screenshots and branch `stage4-hybrid`).
  - **v2:** Full schema in `db/schema.sql` with 8 seeded resources, 5 two-hour slots (`08:00–18:00`), user roles (`student`, `staff`, `admin`), and JSON API routes (`/api/resources`, `/api/bookings`). Direct inspection of `lab-booking-1.0.tar` (`EV-ARC-01`, built `2026-12-10`) confirms the v2 `app/app.py` (`13,244 B`) is packaged inside that archive, while `app/app.py` on `main` is commented out.
- **Verified Runtime Versions:** Docker configs and `lab-booking-1.0.tar` verify **`Python 3.12.16`** (`python:3.12-slim`) and **`PostgreSQL 16`** (`postgres:16`). The Stage 1 and Stage 4 VMs install default Linux `apt` packages, whose exact Python and PostgreSQL versions are not recorded in the repository.

### 1.3 Summary of the Four Deployment Approaches

| Stage | Where the App Runs | Where the Database Runs | Traffic Entry | Config Method |
|---|---|---|---|---|
| **1. VM** | Gunicorn (`systemd`) on Linux VM | Local PostgreSQL on same VM | Nginx reverse proxy (`:80 → :5000`) | `systemd Environment=` |
| **2. Docker** | `web` container (`lab-booking:1.0`) | `db` container (`postgres:16` + `pgdata`) | Docker bridge `labnet` (`8080:5000`) | CLI `-e` / `.env` |
| **3. Kubernetes** | Minikube `Deployment` (2 Pods) | Stage 2 `db` container via `labnet` | `NodePort 30080` + `port-forward 8081` | `ConfigMap` + `Secret` |
| **4. Hybrid** | Minikube `Deployment` (2 Pods) | External VM PostgreSQL (`:5432`) | `NodePort 30080` + `port-forward 8081` | `ConfigMap` (VM IP) + `Secret` |

---

## Page 3 — 2. Stage 1 (VM) & Stage 2 (Docker) Evidence

### 2.1 Stage 1 — Virtual Machine
Stage 1 (`docs/vm-setup.md`, `vm/app.service`, `vm/nginx-app.conf`) runs PostgreSQL, a Python virtual environment, Gunicorn (`-w 2 -b 127.0.0.1:5000`), and Nginx port `80` inside one Kali Linux VM on VMware NAT. The `systemd` service uses `Restart=always` so Linux automatically restarts Gunicorn if the process crashes.
- **Figure 3 `[Verified Execution — EV-S1-03]`:** `docs/image-3.png` — *`systemctl status app` showing `active (running)`, `57.5 MiB` service RAM (`peak 57.7M`), and automatic `systemd` restart after `pkill -f gunicorn`.*
- **Other Verified Stage 1 Evidence:** `EV-S1-01` (`docs/image.png`) shows 4 bookings loaded in a host browser at `192.168.92.128/bookings`. `EV-S1-02` (`docs/image-2.png`) records idle VM memory (`1.3 GiB` used of `7.7 GiB`) and root disk space (`23 GiB` of `38 GiB`, `65%`).
- **Evidence Limits:** Process restart proves local app supervision, not database survival across a PostgreSQL or VM reboot. Earlier files `image-4.png` and `image-5.png` were duplicate crops of `image.png` deleted in commit `ce48129`; Nginx status, duplicate-rejection, and PostgreSQL memory captures are not available.

### 2.2 Stage 2 — Docker Containers
Stage 2 (`docs/docker-setup.md`, `docker/Dockerfile`, `docker-compose.yml`) splits the system into two containers on bridge network `labnet`: `web` (`lab-booking:1.0`, `python:3.12-slim`, non-root user `labuser`, port `8080:5000`) and `db` (`postgres:16`, saving data to named volume `pgdata`). Exporting `lab-booking:1.0` produced `lab-booking-1.0.tar` (`50.09 MB` compressed; `142.80 MB` uncompressed layers; `Python 3.12.16`, `EV-ARC-01`).
- **Figure 4 `[Verified Execution — EV-S2-02]`:** `docs/stage2/docker_ps.png.png` — *`docker ps` showing both `web` (`8080→5000`) and `db` (`5432`) running.*
- **Figure 5 `[Verified Execution — EV-S2-04]`:** `docs/stage2/error.png.png` — *Browser at `localhost:8080` showing duplicate-slot rejection ("This slot is already booked").*
- **Other Verified Stage 2 Evidence:** `EV-S2-01` confirms three uniform warm starts (`1.72`, `1.63`, `1.71 s`; average **`1.69 s`**) and Dec 6 image sizes (`204 MB` + `667 MB` = **`871 MB`**). `EV-S2-03` displays a saved booking.
- **Evidence Limits:** Config files verify no restart policy and a `pgdata` volume mount, but runtime captures for `docker stats --no-stream`, `docker system df -v`, `docker stop web`, and volume survival after `docker rm -f db` are not available.

---

## Page 4 — 3. Stage 3 (Kubernetes / Minikube) Evidence

- **Figure 6 `[Conceptual Illustration — AST-05]`:** `docs/assets/images/05-kubernetes-cluster.png` — *Conceptual Kubernetes layout with a control plane, service layer, and distributed worker pods (illustrative only).*

### 3.1 Kubernetes Manifests & Networking
Stage 3 (`k8s/stage3/`, `docs/k8s-setup.md`) runs `lab-booking:1.0` inside Minikube (`--driver=docker --kubernetes-version=v1.31.0` in setup guide):
- **`Deployment/lab-booking`:** Runs `2` replicas (`imagePullPolicy: IfNotPresent`) with an HTTP `readinessProbe` on `/health:5000` (`initialDelaySeconds: 5`, `periodSeconds: 5`) so traffic only reaches ready Pods.
- **`Service/lab-booking-svc`:** Exposes `NodePort 30080` load-balancing across Pods labeled `app: lab-booking`. Local traffic uses `kubectl port-forward svc/lab-booking-svc 8081:5000` because attaching Minikube to `labnet` caused `minikube service --url` to fail (`PRB-S3-01`).
- **`ConfigMap` & `Secret`:** `lab-config` holds `DB_HOST: 172.18.0.2` (Stage 2 `db` container IP), while `db-secret` is created via `kubectl create secret` so passwords stay out of YAML files.

### 3.2 Verified Stage 3 Evidence
- **Figure 7 `[Verified Execution — EV-S3-01]`:** `docs/stage 3/Screenshot 2026-12-12 000156.png` — *Terminal capture verifying 2 running Pods, active `port-forward`, `DB_PASSWORD` Secret injection (`1`), automatic Pod replacement after `kubectl delete pod`, and single-command scaling `2 → 4 → 2` (all 4 Pods reaching `1/1 Running`).*
- **Evidence Limits:** Browser screenshot at `localhost:8081`, `kubectl get svc`, DB reachability capture, and timed startup, RAM, node disk, and recovery measurements are not available.

---

## Page 5 — 4. Stage 4 (Hybrid Deployment) Evidence

- **Figure 8 `[Conceptual Illustration — AST-06]`:** `docs/assets/images/06-hybrid-deployment.png` — *Conceptual Hybrid layout linking a Kubernetes application cluster to an external VM database server (illustrative only).*

### 4.1 Why Separate Stateless App and Stateful Database
Stage 4 (`hybrid/app-deployment-hybrid.yaml`, `hybrid/explanation.md`) keeps the stateless Flask Pods in Minikube while placing the stateful PostgreSQL database on an external VM (TCP `5432`, configured with `listen_addresses = '*'` and `pg_hba.conf`). This keeps booking data outside the Kubernetes Pod lifecycle while keeping single-command scaling and Pod self-healing. Moving from Stage 3 to Stage 4 requires changing only `DB_HOST` in `ConfigMap/lab-config`.

### 4.2 Verified Stage 4 Evidence & Discrepancies
- **Figure 9 `[Verified Execution — EV-S4-02]`:** `hybrid/screenshots/pods-running.png` — *`kubectl get pods` (2 Pods `1/1 Running`) and `ConfigMap/lab-config` showing `DB_HOST: 192.168.119.144`.*
- **Figure 10 `[Verified Execution — EV-S4-03]`:** `hybrid/screenshots/hybrid-booking.png` — *Browser at `localhost:8081` showing the v1.5 styled booking grid backed by the external VM database.*
- **Other Verified Stage 4 Captures:** `EV-S4-04` (`hybrid-bookings-list.png`) displays 2 stored bookings. `EV-S4-05` (`self-healing-persistence.png`) confirms ReplicaSet replacement after deleting a Pod (`rl79z` `1/1 Running`, `AGE 16s`—qualitative replacement proof only, not a timed recovery measurement). `EV-S4-06` (`scaling-4-replicas.png`) confirms 1-command scaling (`2/4 Ready` at `3s`). `EV-S4-01` provides the Hybrid design diagram.
- **Discrepancies & Security Notes:** The YAML file sets `DB_HOST: 192.168.92.128`, whereas captures show `192.168.119.144` (different VMware NAT hosts, `PRB-INT-03`), and Stage 4 guides reference an Ubuntu VM while Stage 1 ran Kali. Also, `pg_hba.conf` allows `0.0.0.0/0` (`PRB-SEC-02`), which should be restricted to the Kubernetes node subnet in production. Post-deletion `/bookings` + VM `psql` checks and numeric metrics are not available.

---

## Page 6 — 5. Measurement Methodology & Table 7 Results

- **Figure 11 `[Conceptual Illustration — AST-08]`:** `docs/assets/images/08-performance-analytics.png` — *Abstract editorial analytics header without numbers (illustrative only).*

### 5.1 Fair Comparison Rules (`docs/measurements/methodology.md`)
1. **Separate Event Boundaries:** VM (`systemctl restart app → /health == ok`) and Docker (`docker start web → /health == ok`) measure external HTTP health. Kubernetes and Hybrid must separately time **Boundary A (`Pod Ready`)** and **Boundary B (`External /health == ok`)** over a fresh tunnel (because `port-forward` drops when its target Pod stops).
2. **Separate Three Resource Layers:** Application, Database, and Platform/Host RAM and disk are always listed separately so Guest OS or Minikube overhead is never counted as Flask usage and shared images are never double-counted.
3. **Exclude Invalid Measurements:** Stage 1's single `0.37 s` run (`EV-S1-02`) is excluded because it used `systemctl start` without verifying body `= "ok"`. Static Pod `AGE` (`10s`, `16s`) is excluded as recovery time, and Minikube `--memory` flags are excluded as measured RAM.

### 5.2 Table 7 — Independent Evidence-Checked Summary (`docs/measurements/table-7-final.md`)

| Metric | Stage 1: VM | Stage 2: Docker | Stage 3: Kubernetes | Stage 4: Hybrid |
|---|---|---|---|---|
| **Startup Time** *(3-trial mean)* | **Not available** *(Single `0.37 s` run `EV-S1-02` excluded as invalid)* | **Verified:** **`1.69 s`** mean (`1.72`, `1.63`, `1.71 s`; range `0.09 s`, `EV-S2-01`) | **Not available** *(No timed `0→2` trials)* | **Not available** *(No timed `0→2` trials)* |
| **Idle Memory (RAM)** *(App / DB / Platform)* | **Verified w/ limit:** App `57.5 MiB` (`EV-S1-03`); VM total `1.3 GiB` (`EV-S1-02`). DB RAM not available. | **Not available** *(No `docker stats` capture)* | **Not available** *(No pod/node stats; `--memory=3000` is a cap)* | **Not available** *(No pod/host stats; `--memory=1800` is a cap)* |
| **Disk Footprint** *(Itemized)* | **Verified w/ limit:** VM root FS `23 GiB` / `38 GiB` (`65%`, `EV-S1-02`). App/DB `du` not available. | **Verified w/ limit:** Images **`871 MB`** (`204`+`667`, `EV-S2-01`); v2 tar `50.09 MB` (`142.80 MB` uncomp.). `system df` not available. | **Verified w/ limit:** Reuses `lab-booking:1.0` + shared Stage 2 DB. Minikube disk not available. | **Verified w/ limit:** Reuses `lab-booking:1.0`. Minikube + Stage 4 VM disk not available. |
| **Fault Behavior & Recovery** | **Verified w/ limit:** `systemd Restart=always` verified (`EV-S1-03`). Recovery time not available. | **Verified w/ limit:** Config has no restart policy (`run-stage2.sh`, `compose`, `8f8a927`). Stop capture not available. | **Verified w/ limit:** ReplicaSet recreates Pod (`EV-S3-01`). Timed recovery not available. | **Verified w/ limit:** ReplicaSet recreates Pod (`EV-S4-05`). Timed recovery not available. |
| **Database Persistence** | **Not available** *(Process restart ≠ DB proof)* | **Verified w/ limit:** `pgdata` volume mount verified in config (`EV-S2-03` display). Removal survival capture not available. | **Not available** *(No browser/DB check in `EV-S3-01`)* | **Not available** *(No post-delete reload or VM `psql` check)* |
| **Effort for 4 Copies** | **Verified w/ limit:** Config shows single port `5000`; requires unit copies + Nginx `upstream` (`≥7` cmds, not executed). | **Verified w/ limit:** Config hardcodes `8080:5000`; requires 4 port-mapped runs or proxy (`≥5` cmds, not executed). | **Verified:** **`1` command** (`kubectl scale --replicas=4` → `4/4 Running`, `EV-S3-01`). | **Verified w/ limit:** **`1` command** (`EV-S4-06`; captured `2/4 Ready` at `3s`). |

*Chart Source:* Verified Stage 2 data plot (`EV-S2-01`) accompanies Table 7 in the PDF export. Original protected `docs/measurements.md` was left untouched.

---

## Page 7 — 6. Comparative Analysis, Limitations & Problems Solved

- **Figure 12 `[Conceptual Illustration — AST-10]`:** `docs/assets/images/10-self-healing.png` — *Node failure and automatic replacement concept (illustrative only).*
- **Figure 13 `[Conceptual Illustration — AST-11]`:** `docs/assets/images/11-scalability.png` — *Horizontal scaling from two pods to four balanced pods (illustrative only).*

### 6.1 Evidence-Based Findings (No Unverified Rankings)
- **VM Memory Overhead (Stage 1):** Flask/Gunicorn (`57.5 MiB`) is a small fraction of the idle Kali VM (`1.3 GiB`), showing how much memory a full guest operating system adds.
- **Image vs. OS Disk Contrast (Partial):** Stage 2 container images (`871 MB` combined; `142.80 MB` uncompressed for the v2 app archive) are much smaller than the Stage 1 VM root filesystem (`23 GiB`), though host volume and cluster overhead are not fully measured.
- **Predictable Container Restarts (Stage 2):** Three standardized Docker warm-start trials averaged **`1.69 s`** with only `0.09 s` variation (`EV-S2-01`).
- **Scaling & Self-Healing Simplicity (Stages 3–4):** Kubernetes and Hybrid scale from 2 to 4 replicas with **`1` command** and built-in Service load balancing, whereas VM and Docker configs require manual multi-port or reverse-proxy changes. Both Kubernetes stages also automatically replace deleted Pods.

### 6.2 Evidence Availability & Study Limitations
Read-only runtime checks on this documentation workstation confirmed that Docker Desktop's engine is stopped and Minikube, VirtualBox, and VMware are not installed. Therefore, 9 of the 24 Table 7 cells remain `Not available`, and no overall "fastest" or "lowest-RAM" winner is claimed. In addition, historical screenshots come from three app builds (v1, v1.5, v2) run on different host machines, and no stage has an archived database-restart persistence capture.

### 6.3 Summary of Engineering Problems & Resolutions (`docs/evidence/problems-and-resolutions.md`)

| ID | Stage | Issue | Cause (Reported or Suspected) | Resolution / Status |
|---|---|---|---|---|
| `PRB-S1-01/02/04` | Stage 1 | Apache on port 80; PostgreSQL collation error; `203/EXEC` | Preinstalled Apache; `glibc` upgrade; wrong unit path | Resolved: Removed Apache; refreshed collations; fixed `kali` path (`EV-S1-03`). |
| `PRB-S1-03/06` | Stage 1 | VM NAT DNS failure; `image-4/5` deleted (`ce48129`); wrong caption | NAT drop; prior deletion commit | Open DNS note; accurate captions recorded in `EVIDENCE_INDEX.md`. |
| `PRB-S2-01/02/03` | Stage 2 | CRLF script error; stale `pgdata`; `run-stage2.sh` queries `equipment` | Windows line endings; old volume; v1→v2 schema shift | `.gitattributes` enforces LF (`dcdbd40`); Compose workaround noted. |
| `PRB-S3-01/02/04` | Stage 3 | `minikube service --url` 3-IP error; `APISERVER_MISSING`; DB IP shift | Dual `labnet` network; K8s version/RAM; Docker DHCP | Resolved: `port-forward` (`EV-S3-01`), pinned `v1.31.0`, updated `ConfigMap`. |
| `PRB-INT-01/02/03` | Cross | Commented `app.py` vs `lab-booking-1.0.tar`; v1/v1.5/v2 & VM IP/OS drift | Mid-term updates across separate hosts | Documented accurately across report, slides, and evidence index. |
| `PRB-SEC-01/02` | Security | Plaintext secret lines in `docs/vm-setup.md` *(redacted)*; Hybrid `0.0.0.0/0` | Accidental paste; broad NAT lab rule | Security advisory logged; protected files untouched. |

---

## Page 8 — 7. Conclusion, Contributions, AI Disclosure & References

- **Figure 14 `[Conceptual Illustration — AST-12]`:** `docs/assets/images/12-engineering-future.png` — *Closing editorial view linking physical lab instruments with digital infrastructure (illustrative only).*

### 7.1 Conclusion
The LabBook project shows how separating configuration from code lets a containerized web app (`lab-booking:1.0`) run across Docker, Kubernetes, and Hybrid setups using only environment variables and `ConfigMap`/`Secret` values. Database-level unique indexing protects booking accuracy under multiple workers and replicas. Kubernetes and Hybrid clearly reduce horizontal scaling effort to a single command (`kubectl scale`), while full numeric rankings across all four stages require completing the missing startup, idle memory, cluster disk, and database persistence measurements on live machines.

### 7.2 Team Contributions & Governance (`docs/report/team-contributions.md`)
- **Verified Git History Across All Branches (19 commits):** `yousef` / `Yousef Hany` authored 17 commits (16 on `main` + `b3bfb61` on `origin/stage3-k8s`) covering repo setup, Stage 1 (`61188ba`), Stage 2 integration (`6b8b574`), `lab-booking-1.0.tar` (`c730c22`), and Stages 3–4 integration (`bb9ec6b`, `2026-12-21`). `abdallah240100184` authored 1 commit (`7f4196f`, `files (1).zip`). `Mahmoud Mohamed` authored 1 commit (`f797635` on `origin/stage4-hybrid`, `2026-12-19`, 9 Stage 4 files and captures). PR `#2` remains open.
- **Stage Roles in Setup Guides:** Setup guides reference Abdullah (Stage 2), Amina / Omnia (Stage 3; Git authorship not independently verified), Mahmoud Mohamed (Stage 4 and reviewer), and Hadi (documentation and reports). Student IDs, hours, and percentage splits are unconfirmed and recorded transparently in `docs/report/team-contributions.md`.
- **Hadi Nossair's Isolated Deliverables (`docs/hadi-visual-assets`):** Completed all 12 conceptual illustrations, visual system guide, evidence index, problems log, independent Table 7 package, 8-page PDF report, 17-slide PPTX deck with full speaker notes, live demo script, 3-minute backup video plan, Team Speaker Guide PDF, and the complete personal submission package (`deliverables/Hadi_Nossair_Final_Deliverables/`) without modifying any protected file.

### 7.3 AI Disclosure & Backup Demonstration Video
- **AI Disclosure:** AI image generation created the 12 conceptual editorial illustrations (`docs/assets/images/`, labeled `[Conceptual Illustration]`). An AI assistant helped audit repository files, check calculations, format Markdown, and build the PDF and PPTX layouts under human review. **AI did not deploy any environment, run any server test, capture any screenshot, or invent any benchmark number.**
- **Backup Video (~3 min):** A complete 3-minute shot list and verbatim narration script are provided in `docs/demo/backup-video.md`. No `.mp4` file was produced because live Stage 1–4 runtimes are unavailable on this workstation and synthetic terminal recordings are not used.

### 7.4 References
1. Repository Source & Stage Guides: `github.com/yousef-hany13/lab-booking` (`db/schema.sql`, `vm/`, `docker/`, `k8s/stage3/`, `hybrid/`, `lab-booking-1.0.tar`, `docs/vm-setup.md`, `docs/docker-setup.md`, `docs/k8s-setup.md`, `hybrid/explanation.md`, `RUN_GUIDE.md`).
2. Pallets Projects, *Flask Documentation*, https://flask.palletsprojects.com/
3. Gunicorn Contributors, *Gunicorn WSGI HTTP Server Documentation*, https://docs.gunicorn.org/
4. PostgreSQL Global Development Group, *PostgreSQL 16 Documentation — Partial Indexes & `pg_hba.conf`*, https://www.postgresql.org/docs/16/
5. Docker Inc., *Docker Engine, Volumes & Networking Documentation*, https://docs.docker.com/
6. Cloud Native Computing Foundation (CNCF), *Kubernetes Deployments, Services, Readiness Probes & Minikube Documentation*, https://kubernetes.io/docs/ & https://minikube.sigs.k8s.io/docs/
