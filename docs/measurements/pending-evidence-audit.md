# LABBOOK — Read-Only Table 7 Pending Evidence Audit

**Project:** `LABBOOK — ONE SERVICE. FOUR WAYS.` (CET322 Introduction to Cloud Computing)  
**Owner:** Hadi (Measurement Coordination)  
**Audit Date:** `2026-12-22`  
**Mode:** Strictly Read-Only Evidence & Forensic Repository Audit *(No deployments executed; Table 7 not modified; zero protected or teammate files modified; zero teammate task assignments)*

---

## 1. Forensic Inspection Scope

To guarantee no existing measurement, log, or screenshot was overlooked anywhere in the repository, this audit inspected:
1. **All 14 original Tier A files** (`docs/image.png`, `docs/image-2.png`, `docs/image-3.png`, `docs/stage2/*`, `docs/stage 3/*`, `hybrid/architecture-diagram.png`, `hybrid/screenshots/*`).
2. **All 4 Git branches & full commit history (`17` commits on `main`):** `main`, `origin/stage2-docker`, `origin/stage3-k8s`, `origin/stage4-hybrid`, including full `git log --all -p` history of `docs/measurements.md`.
3. **Deleted historical blobs (extracted read-only outside repo):** `61188ba:docs/image-1.png`, `61188ba:docs/image-4.png`, `61188ba:docs/image-5.png` (deleted in `ce48129`), and `7f4196f:files (1).zip` (containing `Stage2_Docker_Package.zip`, deleted in `8f8a927`).
4. **All configuration, manifest, script, and documentation files:** `vm/*`, `docker/*`, `docker-compose.yml`, `k8s/stage3/*`, `hybrid/*`, `db/schema.sql`, `docs/vm-setup.md`, `docs/docker-setup.md`, `docs/k8s-setup.md`, `RUN_GUIDE.md`, `PROJECT_OVERVIEW_EN.*`, and OCI metadata inside `lab-booking-1.0.tar`.

---

## 2. Classification Definitions & Executive Summary

| Classification | Strict Criterion | Cell Count (out of 24 Table 7 Cells) |
|---|---|---:|
| **`VERIFIED`** | Directly supported by existing verified execution evidence using a valid method | **3** |
| **`PARTIALLY VERIFIED`** | Only some required layers, qualitative behaviors, or configuration facts are verified; runtime or sub-layer gaps remain | **9** |
| **`PENDING`** | No sufficient evidence exists anywhere in the repository or Git history | **11** |
| **`INVALID`** | An existing repository value/capture exists, but its measurement method is invalid for standardized Table 7 reporting | **1** *(+ 2 invalid-use pitfalls inside Partial/Pending cells)* |

### Key Forensic Findings (Zero Hidden Numeric Measurements Found)
1. **Deleted Stage 1 Screenshots Contain Zero New Evidence:** Forensic inspection of `61188ba` proves `docs/image-1.png` was an earlier crop of `docs/image-3.png` (identical PID `5244`, `57.5M`), and `docs/image-4.png` and `docs/image-5.png` (`34,816 B` each) were **byte-identical crops of `docs/image.png`** (the bookings table). No deleted Nginx, duplicate-rejection, or measurement captures exist in Git history.
2. **Deleted `files (1).zip` (`7f4196f`) Contains Zero Measurements:** Its inner archive `Stage2_Docker_Package.zip` holds only `Dockerfile`, `run-stage2.sh`, `.dockerignore`, and `docs/docker-setup.md` (already on `main`).
3. **Historical `docs/measurements.md` Diff (`8f8a927` vs. `bb9ec6b`):** In commit `8f8a927` (still visible on `origin/stage4-hybrid`), Stage 2 *"Behaviour when stopped"* originally read `stays stopped (no restart policy)` before commit `bb9ec6b` replaced it with `"finished"`. Inspection of `docker/run-stage2.sh L37–43` and `docker-compose.yml L17–33` confirms **no restart policy is configured** (`PARTIALLY VERIFIED` at config level; still lacks a runtime `docker stop web` + `docker ps -a` capture).
4. **Configuration Flags & Archive Sizes Are NOT Measured Runtime Metrics:**
   - `--memory=3000` (`docs/k8s-setup.md L9`) and `--memory=1800` (`hybrid/explanation.md L39`) are Minikube **allocation caps**, not measured idle RAM.
   - `lab-booking-1.0.tar` (`50,085,376 B` = `50.09 MB` compressed on disk; `50.07 MB` sum of 13 OCI blobs) is a compressed export archive, distinct from its unpacked Docker image size (`204 MB` in `EV-S2-01`).
   - Stage 1's Kali VM metrics (`1.3 GiB` RAM, `23 GiB` disk, IP `192.168.92.128`) **cannot** be copied into Stage 4 Hybrid without host confirmation, because Stage 4 captures (`EV-S4-02`, `EV-S4-01`) ran against a different VM IP (`192.168.119.144`, documented as Ubuntu VM).
5. **Three Invalid-Method Traps Prevented:**
   - Stage 1 `0.37 s` (`EV-S1-02`) → **`INVALID`** for standardized 3-trial startup (`systemctl start` instead of `restart`; `curl >/dev/null` passes on HTTP `500` without checking body `= "ok"`; 1 trial only).
   - Stage 1 `systemd` restart (`EV-S1-03`) → **`INVALID`** as database persistence proof (process supervision ≠ DB persistence across PostgreSQL/VM reboot).
   - Stage 3/4 `kubectl get pods` `AGE` (`10s` in `EV-S3-01`; `16s` in `EV-S4-05`) → **`INVALID`** as recovery duration (`AGE` measures elapsed existence at command execution, not instrumented fault-to-ready time).

---

## 3. Complete Cell-by-Cell Audit of Table 7 (All 24 Cells)

*(Already-`VERIFIED` cells are included concisely for completeness; every `PENDING`, `PARTIALLY VERIFIED`, and `INVALID` cell reports all 5 required audit questions.)*

### Row 1 — Startup Time (3-Trial Standardized Mean)

| Stage | Status | Can Existing Evidence Resolve It? | Exact Evidence Location & ID | What Is Missing (If Unresolved) | Requires New Technical Test? |
|---|---|---|---|---|---|
| **Stage 1: VM** | **`INVALID`** | **No** *(existing capture fails standardized method)* | `docs/image-2.png` (`EV-S1-02`): `real 0.37s` (1 run) | Ran `systemctl start` (not `restart`), checked curl exit code (`>/dev/null`) without verifying body `= "ok"`, and ran only 1 trial instead of 3. | **Yes** — 3 uniform trials of `systemctl restart app → curl /health == "ok"`. |
| **Stage 2: Docker** | **`VERIFIED`** | **Yes (Already Resolved)** | `docs/stage2/Screenshot 2026-12-06 205210.png` (`EV-S2-01`) | None — 3 standardized trials (`1.71893`, `1.6255`, `1.71437 s`) → mean **`1.69 s`**, range `1.63–1.72 s` (`docker start web → /health == "ok"`). | **No.** |
| **Stage 3: Kubernetes** | **`PENDING`** | **No** | None (`docs/stage 3/Screenshot 2026-12-12 000156.png` `EV-S3-01` has static pod `AGE` only; `docs/measurements.md` has placeholder `"finished"`) | 3 independent cold-start trials (`scale 0 → 2`) recording **Boundary A (`Pod Ready`)** and **Boundary B (`External /health == "ok"`)** separately. | **Yes.** |
| **Stage 4: Hybrid** | **`PENDING`** | **No** | None (`hybrid/screenshots/*` show pod `AGE` only; `docs/measurements.md` blank) | 3 independent cold-start trials (`scale 0 → 2` against running VM PostgreSQL) recording **Boundary A (`Pod Ready`)** and **Boundary B (`External /health == "ok"`)**. | **Yes.** |

---

### Row 2 — Idle RAM (3-Layer Separation: App / DB / Platform)

| Stage | Status | Can Existing Evidence Resolve It? | Exact Evidence Location & ID | What Is Missing (If Unresolved) | Requires New Technical Test? |
|---|---|---|---|---|---|
| **Stage 1: VM** | **`PARTIALLY VERIFIED`** | **Partially** (Layers 1 & 3 resolved; Layer 2 missing) | Layer 1 (App): **`57.5 MiB`** (`peak 57.7M`) in `docs/image-3.png` (`EV-S1-03`).<br>Layer 3 (VM Total): **`1.3 GiB` / `7.7 GiB`** (`free -h`) in `docs/image-2.png` (`EV-S1-02`). | Layer 2 (**PostgreSQL cgroup RAM** via `systemctl status postgresql`) and confirmation of 30s idle wait across 3 samples. | **Yes** (Layer 2 DB RAM + idle confirmation). |
| **Stage 2: Docker** | **`PENDING`** | **No** | None (0 `docker stats` outputs across all branches and deleted zips) | `docker stats --no-stream` for `web` (Layer 1) and `db` (Layer 2), plus Docker Engine/Desktop VM RAM note (Layer 3). | **Yes.** |
| **Stage 3: Kubernetes** | **`PENDING`** | **No** | None (`docs/k8s-setup.md L9` `--memory=3000` is an allocation cap, NOT measured idle RAM) | Layer 1 (`kubectl top pods` / `crictl stats` for 2 Pods), Layer 2 (`docker stats db`), Layer 3 (`docker stats minikube`). | **Yes.** |
| **Stage 4: Hybrid** | **`PENDING`** | **No** | None (`hybrid/explanation.md L39` `--memory=1800` is a cap; Stage 1 Kali VM `1.3 GiB` cannot be assumed for Stage 4 Ubuntu VM `192.168.119.144`) | Layer 1 (2 K8s Pods RAM), Layer 2 (Stage 4 VM `postgresql` cgroup RAM), Layer 3 (Minikube node + Stage 4 VM `free -h`). | **Yes.** |

---

### Row 3 — Disk Footprint (Itemized Non-Overlapping Layers)

| Stage | Status | Can Existing Evidence Resolve It? | Exact Evidence Location & ID | What Is Missing (If Unresolved) | Requires New Technical Test? |
|---|---|---|---|---|---|
| **Stage 1: VM** | **`PARTIALLY VERIFIED`** | **Partially** (Layer 3 resolved; Layers 1–2 missing) | Layer 3 (Guest Root FS): **`23 GiB` used of `38 GiB` (`65%`, `/dev/sda1`)** in `docs/image-2.png` (`EV-S1-02`). | Layer 1 (`du -sh ~/project/app`) and Layer 2 (`du -sh /var/lib/postgresql`). | **Yes** (App/DB `du -sh` sub-layers only). |
| **Stage 2: Docker** | **`PARTIALLY VERIFIED`** | **Partially** (Layers 1 & 2 images resolved; volumes & writable layers missing) | Layer 1 (App image): **`204 MB`** (`lab-booking:1.0`); Layer 2 (DB image): **`667 MB`** (`postgres:16`); combined **`871 MB`** in `docs/stage2/Screenshot 2026-12-06 205210.png` (`EV-S2-01`). Compressed tar `lab-booking-1.0.tar` = `50.09 MB` on disk. | `pgdata` volume size, container writable layers, and build cache via `docker system df -v`. | **Yes** (`docker system df -v` only). |
| **Stage 3: Kubernetes** | **`PARTIALLY VERIFIED`** | **Partially** (Shared artifact sizes known; Minikube cluster storage missing) | `k8s/stage3/deployment.yaml L19` & `docs/k8s-setup.md L13, L16–19` confirm reuse of `lab-booking:1.0` (`204 MB` unpacked in `EV-S2-01`, `50.09 MB` tar) and shared Stage 2 `db` container (`667 MB`, not double-counted). | Unpacked image verification inside Minikube (`minikube image ls`) + Minikube node/cluster disk footprint (`docker system df`, `minikube ssh -- df -h /`). | **Yes.** |
| **Stage 4: Hybrid** | **`PARTIALLY VERIFIED`** | **Partially** (App image known; Minikube + active Stage 4 VM disk missing) | `hybrid/app-deployment-hybrid.yaml L27` confirms reuse of `lab-booking:1.0` (`204 MB` in `EV-S2-01`, `50.09 MB` tar). | Minikube node/cluster disk + Stage 4 VM (`192.168.119.144`) `df -h /` and `du -sh /var/lib/postgresql` (cannot assume Kali `23 GiB` without host confirmation). | **Yes.** |

---

### Row 4 — Fault Behaviour When Stopped & Instrumented Recovery Time

| Stage | Status | Can Existing Evidence Resolve It? | Exact Evidence Location & ID | What Is Missing (If Unresolved) | Requires New Technical Test? |
|---|---|---|---|---|---|
| **Stage 1: VM** | **`PARTIALLY VERIFIED`** | **Partially** (Qualitative behavior verified; recovery time missing) | `vm/app.service L10` (`Restart=always`) + `docs/image-3.png` (`EV-S1-03`) & `docs/image-2.png` (`EV-S1-02`, `sudo pkill -f gunicorn`) prove `systemd` auto-restarts Gunicorn. | Instrumented recovery duration (`s`) from `kill -9 $OLD_PID` until new `MainPID` is active AND `curl /health == "ok"`. | **Yes** (timed recovery only). |
| **Stage 2: Docker** | **`PARTIALLY VERIFIED`** | **Partially** (Config-level behavior verified; runtime capture missing) | `docker/run-stage2.sh L37–43`, `docker-compose.yml L17–33`, `docs/docker-setup.md L106–112, L172`, and commit `8f8a927:docs/measurements.md` confirm **no restart policy** is set (container stays stopped on `docker stop web`). | Runtime execution capture (`docker stop web` → wait 10s → `docker ps -a` showing `Exited`). | **Yes** (runtime confirmation capture). |
| **Stage 3: Kubernetes** | **`PARTIALLY VERIFIED`** | **Partially** (Qualitative self-healing verified; recovery time missing) | `docs/stage 3/Screenshot 2026-12-12 000156.png` (`EV-S3-01`) proves `kubectl delete pod` triggers automatic ReplicaSet replacement (`r7l6v` → `1/1 Running`). | Instrumented recovery duration (`s`) from `kubectl delete pod` to replacement `Ready` (Boundary A) and fresh `/health == "ok"` (Boundary B). *(Using `AGE 10s` would be `INVALID`.)* | **Yes** (timed recovery only). |
| **Stage 4: Hybrid** | **`PARTIALLY VERIFIED`** | **Partially** (Qualitative self-healing verified; `AGE 16s` as recovery time is **`INVALID`**) | `hybrid/screenshots/self-healing-persistence.png` (`EV-S4-05`) proves `kubectl delete pod` triggers automatic ReplicaSet replacement (`rl79z` `1/1 Running`). | Instrumented recovery duration (`s`) for Boundaries A & B. *(Extracting `16 s` from `AGE 16s` is **`INVALID`**.)* | **Yes** (timed recovery only). |

---

### Row 5 — Database Persistence Proof (Booking Survives Fault / Restart)

| Stage | Status | Can Existing Evidence Resolve It? | Exact Evidence Location & ID | What Is Missing (If Unresolved) | Requires New Technical Test? |
|---|---|---|---|---|---|
| **Stage 1: VM** | **`PENDING`** | **No** *(using `EV-S1-03` `systemd` restart as persistence is **`INVALID`**)* | `docs/image.png` (`EV-S1-01`) shows 4 rows without timestamp/restart context; `docs/image-3.png` (`EV-S1-03`) proves Gunicorn restart only. | Before/after capture proving a booking survives `systemctl restart postgresql` or a full VM reboot. | **Yes.** |
| **Stage 2: Docker** | **`PARTIALLY VERIFIED`** | **Partially** (Named volume mount verified in config; survival capture missing) | `docker-compose.yml L11`, `docker/run-stage2.sh L20`, and `docs/docker-setup.md L95` verify `pgdata:/var/lib/postgresql/data` volume mount; `docs/stage2/booking.png.png` (`EV-S2-03`) shows a booking without DB-removal context. | Runtime survival capture (`stage2-volume-kept.png`) proving bookings persist after `docker rm -f db` and recreating `db` with `-v pgdata:...`. | **Yes.** |
| **Stage 3: Kubernetes** | **`PENDING`** | **No** | None (`EV-S3-01` has zero browser or database read/write captures) | Browser `/bookings` (or DB query) before and after `kubectl delete pod` proving booking persistence. | **Yes.** |
| **Stage 4: Hybrid** | **`PENDING`** | **No** | `hybrid/screenshots/hybrid-bookings-list.png` (`EV-S4-04`) and `hybrid/screenshots/self-healing-persistence.png` (`EV-S4-05`) are unlinked captures with no VM `psql` check. | Sequential proof showing booking created → `kubectl delete pod` → replacement Ready → `/bookings` reload **and** VM `psql` row check. | **Yes.** |

---

### Row 6 — Effort to Run 4 Copies (Command Count & Manual Edits)

| Stage | Status | Can Existing Evidence Resolve It? | Exact Evidence Location & ID | What Is Missing (If Unresolved) | Requires New Technical Test? |
|---|---|---|---|---|---|
| **Stage 1: VM** | **`PENDING`** | **No** *(config shows single-instance wiring only)* | `vm/app.service` (hardcoded `127.0.0.1:5000`, non-templated) & `vm/nginx-app.conf` (no `upstream` block); `docs/vm-setup.md L106` says `_fill in (manual steps)_`. | Verified step/command count and execution log for running 4 load-balanced Gunicorn instances behind Nginx `upstream`. | **Yes.** |
| **Stage 2: Docker** | **`PENDING`** | **No** *(config shows single-container wiring only)* | `docker/run-stage2.sh L37` (single `web`, `-p 8080:5000`) & `docker-compose.yml L30` (fixed port `8080:5000`, which prevents `--scale web=4` without proxy/port changes). | Verified command count and proof for running 4 concurrent `web` containers behind a single entry point (or explicit port mapping). | **Yes.** |
| **Stage 3: Kubernetes** | **`VERIFIED`** | **Yes (Already Resolved)** | `docs/stage 3/Screenshot 2026-12-12 000156.png` (`EV-S3-01`) | None — directly proves **`1` command** (`kubectl scale deployment lab-booking --replicas=4`) with all 4 Pods reaching `1/1 Running`. | **No.** |
| **Stage 4: Hybrid** | **`VERIFIED`** *(Command Count)* | **Yes (Command Count Resolved; `4/4 Ready` polish optional)** | `hybrid/screenshots/scaling-4-replicas.png` (`EV-S4-06`) | Command count **`1`** (`kubectl scale deployment lab-booking --replicas=4`) is verified; optional follow-up capture after `readinessProbe` completes (`4/4 Ready` vs. `2/4 Ready` at `3s`). | **No** *(for command count)*; **Optional** *(for `4/4 Ready` screenshot)*. |

---

## 4. Prioritized Resolution Roadmap (Impact-Ranked)

Because **no existing hidden evidence resolves the remaining numeric gaps**, the open tests are prioritized below strictly by analytical importance to Table 7 (no tasks assigned; status remains `[PENDING — EXTERNAL CONFIRMATION REQUIRED]`):

### Priority 0 — Critical Blockers (Required to Enable Any Fair Cross-Stage Comparison)
1. **Standardized 3-Trial Startup Time** for **Stage 1 (VM)** (replacing `INVALID` `0.37 s`), **Stage 3 (K8s — Boundaries A & B)**, and **Stage 4 (Hybrid — Boundaries A & B)** — currently only Stage 2 (`1.69 s`) has a valid 3-trial mean.
2. **Idle RAM (3-Layer Split)** for **Stage 2 (`docker stats`)**, **Stage 3 (`Pods` / `db` / `minikube`)**, **Stage 4 (`Pods` / `VM PG` / `hosts`)**, plus **Stage 1 Layer 2 (`systemctl status postgresql`)** — currently zero cross-stage RAM comparisons are possible.
3. **Database Persistence Runtime Proofs** across **Stages 1, 2, 3, and 4** — currently **0 of 4 stages** have a verified before/after DB-persistence capture.

### Priority 1 — High-Value Completeness (Closes Table 7 Disk, Scaling & Recovery Gaps)
4. **Disk Footprint Completion:** Stage 2 `docker system df -v`, Stage 3 Minikube cluster disk, Stage 4 itemized Minikube + active VM disk (`df -h /` + `du -sh`), and Stage 1 App/DB `du -sh`.
5. **Effort for 4 Copies:** Verified command/edit count for **Stage 1 (VM)** and **Stage 2 (Docker)** to compare fairly against verified `1`-command scaling in Stages 3 and 4.
6. **Instrumented Recovery Time (`s`):** Timed fault-to-ready runs for **Stage 1 (VM `kill -9`)**, **Stage 3 (K8s Pod delete)**, and **Stage 4 (Hybrid Pod delete)**, plus Stage 2 `docker stop web` runtime capture.

### Priority 2 — Evidence Hygiene & Polish (Optional Enhancements)
7. Stage 1 Nginx proxy & duplicate-rejection captures; Stage 3 browser `localhost:8081` & `kubectl get svc` capture; Stage 4 `4/4 Ready` scaling capture, clean exported diagram, and VM IP/OS reconciliation (`192.168.119.144` vs `192.168.92.128`, Kali vs Ubuntu).

---

## 5. Follow-Up Verification Addendum (OCI Archive & Local Workstation Check)
- **Direct `lab-booking-1.0.tar` OCI Inspection (`EV-ARC-01`):** Verified `amd64 linux`, **`Python 3.12.16`**, user `labuser`, `gunicorn -w 2 -b 0.0.0.0:5000 app:app`, created `2026-12-10T17:17:47Z`, compressed tar `50.09 MB` (`50,085,376 B`), uncompressed layers `142.80 MB` (`136.18 MiB`), containing v2 `app/app.py` (`13,244 B`, 5 slots `08:00–18:00`, RBAC, JSON API).
- **Safe Local Workstation Check (Read-Only):** Docker Desktop engine is stopped (`open //./pipe/dockerDesktopLinuxEngine` not found); Minikube, VirtualBox (`VBoxManage`), and VMware (`vmrun`) are not installed; `kubectl` has no live cluster. Therefore, live tests for the 9 `NOT AVAILABLE` cells cannot be executed locally.
- **Independent Table 7 Deliverable:** All final audited classifications (`2` `VERIFIED`, `13` `VERIFIED WITH LIMITATION`, `9` `NOT AVAILABLE`, `0` `NOT APPLICABLE`) are published in `docs/measurements/table-7-final.md`, `docs/measurements/table-7-final.csv`, and `docs/measurements/table-7-evidence-notes.md`. Protected `docs/measurements.md` remains untouched.
