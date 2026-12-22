# LABBOOK — Live Demonstration Script & Examiner Guide

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Demonstration Coordinator)  
**Companion Files:** `deliverables/LABBOOK_Final_Presentation.pptx` (17 slides), `docs/demo/team-speaker-guide.md`, and `deliverables/LABBOOK_Team_Speaker_Guide.pdf`.  
**Format:** Speaker-neutral live guide written in simple, direct English. Every live action requires prior rehearsal and has a verified repository screenshot fallback.

---

## 1. Realistic Time Budgets

- **Mode A — Combined Presentation + Focused Live Proof (`11–13 min` slides + `5 min` focused demo):** Deliver all 17 slides cleanly (including each member's dedicated contribution slide on Slides 10–14), then show one pre-warmed proof per stage or walk directly through verified captures (`EV-S1-01`–`EV-S4-06`).
- **Mode B — Standalone Live Demo (`11:30`):** Full four-stage walkthrough below, including realistic `15–25s` waits for Kubernetes readiness probes and `15–25s` screen transitions.

---

## 2. Pre-Demo Rehearsal Checklist (30 Minutes Before Grading)

- [ ] Confirm which app version (`v1`, `v1.5`, or `v2` inside `lab-booking-1.0.tar`) is deployed so live pages match the spoken explanation on Slide 3.
- [ ] **Stage 1 (VM — requires rehearsal):** Confirm VM is running, `systemctl is-active app nginx postgresql` all print `active`, and `http://<VM-IP>/health` returns `ok`.
- [ ] **Stage 2 (Docker — requires rehearsal):** Confirm Docker Desktop is running, `docker ps` shows `web` and `db` Up, and `curl http://localhost:8080/health` returns `ok`.
- [ ] **Stage 3 (Kubernetes — requires rehearsal):** Confirm Minikube is running, `kubectl get pods` shows `2/2 Running`, and `kubectl port-forward svc/lab-booking-svc 8081:5000` works.
- [ ] **Stage 4 (Hybrid — requires rehearsal):** Confirm VM PostgreSQL listens on `:5432`, `ConfigMap/lab-config` points to the active VM IP, and a fresh `port-forward` works.
- [ ] Open the fallback screenshots (`EV-S1-01`–`EV-S4-06`) in a backup tab so there is zero dead time if any live host disconnects.
- [ ] Close `.env`, `vm/app.service`, `docs/vm-setup.md` lines 119–121, and any terminal history showing passwords.

---

## 3. Step-by-Step Live Walkthrough (Mode B: `11:30` Total)

### Step 0 — Opening (`0:00 – 0:45` | `45s`)
- **What to Show:** Slide 4 (`07-four-deployment-models.png`, Conceptual Illustration).
- **What to Say:** *"LabBook lets students reserve shared lab benches and equipment without double-booking. PostgreSQL enforces this rule using a partial unique index. Today we will walk through the same service across four deployment models: a Virtual Machine, Docker Containers, Kubernetes on Minikube, and a Hybrid architecture."*

### Step 1 — Stage 1: Virtual Machine (`0:45 – 2:30` | `1:45`, incl. `15s` screen switch)
- **What to Show *(requires rehearsal)*:** VM terminal running `systemctl status app`, then host browser at `http://<VM-IP>` creating a booking and testing a duplicate slot.
- **What to Say:** *"In Stage 1, PostgreSQL, Gunicorn managed by `systemd`, and Nginx run inside one Linux VM. `app.service` uses `57.5 MiB` of memory inside a `1.3 GiB` VM, and `Restart=always` restarts Gunicorn automatically if the process fails."*
- **What Examiner Observes:** `app.service` `active (running)`; duplicate slot blocked cleanly.
- **Verified Fallback (Slide 5):** `EV-S1-03` (`docs/image-3.png`) and `EV-S1-01` (`docs/image.png`).

### Step 2 — Stage 2: Docker Containers (`2:30 – 4:30` | `2:00`, incl. `20s` screen switch)
- **What to Show *(requires rehearsal)*:** Terminal running `docker ps` and `curl http://localhost:8080/health`, then browser at `http://localhost:8080` showing bookings and duplicate rejection.
- **What to Say:** *"In Stage 2, the app and database run as two isolated containers on bridge network `labnet`. PostgreSQL mounts named volume `pgdata` to keep data outside the container. Across three verified trials, container warm start averaged `1.69` seconds, and the Dec 6 images totaled `871 MB`."*
- **What Examiner Observes:** `web` (`8080→5000`) and `db` (`5432`) both `Up`; `/health` prints `ok`; duplicate booking displays the rejection message.
- **Verified Fallback (Slide 6):** `EV-S2-02` (`docker_ps.png.png`), `EV-S2-04` (`error.png.png`), `EV-S2-01` (`Screenshot 2026-12-06 205210.png`).

### Step 3 — Stage 3: Kubernetes on Minikube (`4:30 – 7:15` | `2:45`, incl. `25s` switch + `35s` readiness waits)
- **What to Show *(requires rehearsal)*:**
  1. `kubectl get pods,svc` and `kubectl exec deploy/lab-booking -- env | grep -c DB_PASSWORD` (prints `1` without displaying the password).
  2. `kubectl delete pod <POD_NAME>` → wait `~15–20s` → `kubectl get pods`.
  3. `kubectl scale deployment lab-booking --replicas=4` → wait `~15–20s` → `kubectl get pods` → scale back to `2`.
- **What to Say:** *"In Stage 3, Kubernetes runs the same container image as two replicas with an HTTP readiness probe on `/health`. Deleting a Pod triggers automatic replacement by the ReplicaSet, and one command scales the service from two replicas to four."*
- **What Examiner Observes:** Replacement Pod reaches `1/1 Running`; 4 Pods come up cleanly behind `lab-booking-svc`.
- **Verified Fallback (Slide 7):** `EV-S3-01` (`docs/stage 3/Screenshot 2026-12-12 000156.png`).

### Step 4 — Stage 4: Hybrid Deployment (`7:15 – 10:00` | `2:45`, incl. `25s` switch + `25s` wait)
- **What to Show *(requires rehearsal)*:**
  1. `kubectl get configmap lab-config -o yaml` showing `DB_HOST` set to the external VM IP.
  2. Browser at `http://localhost:8081` (fresh `port-forward`) creating a booking, then VM `psql` confirming the row is saved on the VM.
  3. Delete one Pod, verify replacement starts, reopen `port-forward` if dropped, and reload `/bookings`.
- **What to Say:** *"In Stage 4, stateless Flask Pods run in Kubernetes while the stateful PostgreSQL database stays on the VM. Only `DB_HOST` in `ConfigMap/lab-config` changes. Stored bookings stay safe on the VM even when Pods restart."*
- **What Examiner Observes:** Booking written through Kubernetes appears inside VM PostgreSQL and stays visible after Pod replacement.
- **Verified Fallback (Slide 8):** `EV-S4-02` (`pods-running.png`), `EV-S4-03` (`hybrid-booking.png`), `EV-S4-04` (`hybrid-bookings-list.png`), `EV-S4-05`, `EV-S4-06`.

### Step 5 — Table 7 Summary & Questions (`10:00 – 11:30` | `1:30`)
- **What to Show:** Slide 9 (Independent Table 7 + verified Stage 2 chart) and Slide 17 (Conclusion & Future Work).
- **What to Say:** *"Table 7 reports only verified numbers and config facts, separates application, database, and host layers, and marks unavailable runtime metrics clearly so we never guess results. We are ready for your questions."*

---

## 4. Examiner Q&A (Direct, Evidence-Based Answers)

| Question | Simple, Verified Answer |
|---|---|
| *Did all four stages run the exact same app code?* | No. Once built as `lab-booking:1.0`, the container image moves across Docker, Kubernetes, and Hybrid using config changes only. Over the semester, however, the app evolved across v1 (Stages 1–2 captures), v1.5 (Stage 4 captures), and v2 (`db/schema.sql` and `lab-booking-1.0.tar`). |
| *How do you stop double-booking with four Kubernetes replicas?* | PostgreSQL enforces a partial unique index (`one_booking_per_slot`) on `(resource_id, slot_date, slot_time)` where `status = 'confirmed'`, so concurrent Pods cannot reserve the same slot. |
| *Why was Stage 1's `0.37 s` startup time excluded from Table 7?* | That single run (`EV-S1-02`) used `systemctl start` instead of `restart` and checked curl's exit code without verifying body `= "ok"`, so it is not comparable to Stage 2's three standardized trials (`1.69 s`). |
| *Why didn't you report `16 s` as Hybrid recovery time from `EV-S4-05`?* | `AGE 16s` only shows how old the new Pod was when `kubectl get pods` ran. True recovery time must be measured from `kubectl delete pod` to replacement readiness. |
| *Why separate RAM into three layers?* | On Stage 1, Flask/Gunicorn uses `57.5 MiB` inside a `1.3 GiB` VM. Separating App, DB, and Platform RAM prevents counting the operating system or Minikube node as application memory. |
| *Why is there no overall "winner" declared in Table 7?* | Nine runtime cells—including K8s/Hybrid startup and RAM, Docker RAM, and DB-restart persistence captures—are not available in the repo and cannot be measured without live runtimes. |
