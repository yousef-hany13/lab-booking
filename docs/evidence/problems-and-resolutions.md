# LABBOOK — Problems Encountered & Resolutions Log

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Demonstration, and Measurement Coordination)  
**Method:** Every item below is based strictly on repository files, Git history, and original screenshots. Verified observations, reported issues, suspected causes, confirmed resolutions, and open items are clearly separated. No passwords or secrets are reproduced.

---

## 1. Stage 1 — Virtual Machine (`docs/vm-setup.md`, `vm/`)

| ID | Type | Problem | Cause (Reported or Suspected) | Status & Resolution |
|---|---|---|---|---|
| `PRB-S1-01` | Reported Issue (`docs/vm-setup.md L93`) | Browser showed the Apache2 default page instead of Nginx on port 80. | Reported: Apache2 was preinstalled on the Kali VM and listening on port 80. | **Confirmed Resolution (Reported):** Stopped, disabled, and removed Apache2, then installed and enabled Nginx. |
| `PRB-S1-02` | Reported Issue (`docs/vm-setup.md L94`) | `CREATE DATABASE appdb` failed with a PostgreSQL collation version mismatch. | Reported: `apt upgrade` updated `glibc` after PostgreSQL was initialized. | **Confirmed Resolution (Reported):** Refreshed collation versions on `template1` and `postgres` before creating `appdb`. |
| `PRB-S1-03` | Reported Issue (`docs/vm-setup.md L95`) | `pip install` failed with DNS name resolution errors. | Reported: VM lost connectivity to its VMware NAT gateway. | **Open Item:** Exact network fix was left as an example note in `docs/vm-setup.md L95` and is not confirmed in the repository. |
| `PRB-S1-04` | Reported Issue (`docs/vm-setup.md L96`) | `app.service` failed with `systemd` error `203/EXEC`. | Reported: A sample template username remained in the unit file paths. | **Confirmed Resolution (Verified in `EV-S1-03`):** Updated paths to user `kali`; `docs/image-3.png` confirms `app.service` is active and running. |
| `PRB-S1-05` | Reported Issue (`docs/vm-setup.md L97`) | Nginx kept showing its default welcome page instead of proxying to port `5000`. | Reported: The default Nginx site stayed enabled and `sites-available/app` was not linked. | **Confirmed Resolution (Reported):** Removed `sites-enabled/default`, linked `sites-available/app`, ran `nginx -t`, and reloaded Nginx. |
| `PRB-S1-06` | Verified Observation (`ce48129`, `docs/vm-setup.md L109–112`) | `docs/vm-setup.md` links missing `image-4.png` and `image-5.png`, and labels `image-2.png` as *"Nginx default page"* even though it is a terminal capture. | Verified in Git: `image-1/4/5.png` were added in `61188ba` (as duplicate crops of `image-3.png` and `image.png`) and removed in `ce48129`. | **Documented in Evidence Index:** Accurate captions are recorded in `docs/evidence/EVIDENCE_INDEX.md` without modifying `docs/vm-setup.md`. |

---

## 2. Stage 2 — Docker Containers (`docs/docker-setup.md`, `docker/`, `RUN_GUIDE.md`)

| ID | Type | Problem | Cause (Reported or Suspected) | Status & Resolution |
|---|---|---|---|---|
| `PRB-S2-01` | Reported Issue (`docs/how_to_run.txt L23`) | Running `docker/run-stage2.sh` on Windows Git Bash could fail with `\r: command not found`. | Reported: Windows CRLF line endings in shell scripts. | **Confirmed Resolution (Verified in `.gitattributes`, `dcdbd40`):** `.gitattributes` enforces LF line endings for scripts and configs. |
| `PRB-S2-02` | Reported Issue (`docs/docker-setup.md L206`, `RUN_GUIDE.md L91`) | Password or schema changes did not apply, leading to HTTP 500 errors. | Reported: Existing Docker volume `pgdata` kept the old database initialization state. | **Confirmed Resolution (Reported):** Documented removing and recreating `pgdata` when resetting non-critical test data. |
| `PRB-S2-03` | Verified Observation (`docker/run-stage2.sh L30` vs `db/schema.sql`) | `run-stage2.sh` waits for `SELECT count(*) FROM equipment` to equal `4`, while `db/schema.sql` creates table `resources` with `8` rows. | Suspected: The wait loop was written for the v1 `equipment` schema and not updated after `dfd18a4`. | **Open Item:** `RUN_GUIDE.md` advises using `docker compose up -d --no-build` instead; script remains untouched per protected-file rules. |

---

## 3. Stage 3 — Kubernetes / Minikube (`docs/k8s-setup.md`, `k8s/stage3/`)

| ID | Type | Problem | Cause (Reported or Suspected) | Status & Resolution |
|---|---|---|---|---|
| `PRB-S3-01` | Reported Issue (`docs/k8s-setup.md L62`) | `minikube service --url` failed with `"container addresses should have 2 values, got 3"`. | Reported: Connecting Minikube to Docker network `labnet` added a third IP address. | **Confirmed Resolution (Verified in `EV-S3-01`):** Switched local access to `kubectl port-forward svc/lab-booking-svc 8081:5000`. |
| `PRB-S3-02` | Reported Issue (`docs/k8s-setup.md L63`) | Minikube failed to start with `K8S_APISERVER_MISSING`. | Reported: Default Kubernetes version or memory settings prevented API server startup. | **Confirmed Resolution (Reported):** Recreated cluster with pinned `--kubernetes-version=v1.31.0 --cpus=2 --memory=3000`. |
| `PRB-S3-03` | Reported Issue (`docs/k8s-setup.md L64–65`) | Pods entered `CreateContainerConfigError` or returned HTTP 500. | Reported: Missing `db-secret`, wrong key name, or mismatched `DB_HOST`/password. | **Confirmed Resolution (Verified in `EV-S3-01`):** Created imperative `db-secret` and checked `DB_PASSWORD` presence (`1`). |
| `PRB-S3-04` | Reported Issue (`docs/k8s-setup.md L66`) | Database connection broke after restarting the Stage 2 `db` container. | Reported: Docker assigned a new dynamic IP on `labnet` after restart. | **Confirmed Resolution (Reported):** Re-inspected `db` IP, updated `ConfigMap/lab-config`, and restarted the Deployment. |

---

## 4. Cross-Stage Integration & Security Advisories (Verified in Repository Audit)

| ID | Type | Problem | Cause (Verified or Suspected) | Status & Resolution |
|---|---|---|---|---|
| `PRB-INT-01` | Verified Observation (`app/app.py`, `lab-booking-1.0.tar`, `RUN_GUIDE.md`) | `app/app.py` on `main` is commented out (legacy v1 code), while the working v2 `app/app.py` (`13,244 B`) lives inside `lab-booking-1.0.tar`. | Suspected: The v2 build was exported to `lab-booking-1.0.tar` (`2026-12-10`) without committing the matching `app.py` to `main`. | **Open Item:** Documented transparently; `app/` remains untouched per protected-file rules. |
| `PRB-INT-02` | Verified Observation (`EV-S1-01`, `EV-S2-03/04`, `EV-S4-03/04`, `EV-ARC-01`) | Three application versions appear across the repository: v1 plain HTML (Stages 1–2), v1.5 styled UI (Stage 4), and v2 RBAC (`db/schema.sql`, `lab-booking-1.0.tar`). | Suspected: Features were added during the semester without re-recording earlier stage captures on one unified build. | **Documented in Report & Slides:** Version evolution is explained accurately across all deliverables without claiming identical code across stages. |
| `PRB-INT-03` | Verified Observation (`hybrid/app-deployment-hybrid.yaml L7` vs `EV-S4-02`) | Hybrid YAML lists `DB_HOST: 192.168.92.128`, whereas Stage 4 captures show `192.168.119.144`; VM OS guides differ between Kali (Stage 1) and Ubuntu (Stage 4). | Suspected: Stages 1 and 4 ran on different local VMware NAT hosts and OS images. | **Documented as Limitation:** Explained transparently so Stage 1 Kali metrics are never assumed for Stage 4's Ubuntu VM. |
| `PRB-DOC-01` | Verified Observation (`docs/measurements.md`, `PROJECT_OVERVIEW_EN.*`) | Legacy `docs/measurements.md` has `"finished"` text instead of numbers, and legacy `PROJECT_OVERVIEW_EN.*` marks Stages 3–4 as unimplemented. | Verified: Legacy summary files were not updated after Stages 3–4 were added. | **Resolved in Hadi's Deliverables:** Independent Table 7 (`docs/measurements/table-7-final.md`), report, and slides supersede legacy drafts cleanly without touching protected files. |
| `PRB-SEC-01` | Verified Security Advisory (`docs/vm-setup.md L119–121`) | Plaintext environment lines for database, admin, and session secrets appear at the end of `docs/vm-setup.md` in Git history. *(No sensitive values are repeated here.)* | Suspected: Accidental paste of local `systemd` settings during setup documentation. | **Advisory Logged:** Protected file `docs/vm-setup.md` untouched; credentials should be rotated and purged by repository maintainers. |
| `PRB-SEC-02` | Verified Security Advisory (`hybrid/explanation.md L27`) | Stage 4 PostgreSQL `pg_hba.conf` setup allows `0.0.0.0/0` (any IPv4 source). | Suspected: Broad CIDR used for convenience inside a local VMware NAT lab. | **Advisory Logged:** Acceptable only in an isolated lab VM; production deployments must restrict access to the Kubernetes node subnet. |
