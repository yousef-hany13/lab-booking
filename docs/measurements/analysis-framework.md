# LABBOOK — Comparative Analysis Framework & Verified Results Summary

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Measurement Coordination)  
**Purpose:** Explain how raw records in `docs/measurements/results-template.csv` are aggregated into `docs/measurements/table-7-final.md` and analyzed fairly without overstating what the available evidence proves.

---

## 1. Calculating Averages & Spread

Only stages with three identically measured trials qualify for an arithmetic mean:
- **Arithmetic Mean:** $\bar{x} = (t_1 + t_2 + t_3) / 3$, rounded to two decimal places.
- **Spread (Range):** $[\min, \max]$ reported alongside the mean so trial consistency is visible.
- **Verified Example (Stage 2 Docker, `EV-S2-01`):** Trials `1.71893 s`, `1.6255 s`, and `1.71437 s` give a mean of **`1.69 s`** and a tight range of `1.63–1.72 s` (`0.09 s` spread, `5.5%` of the mean).
- **Exclusion Rule:** Stage 1's single `0.37 s` run (`EV-S1-02`) used a different command (`systemctl start`) and did not check the response body (`"ok"`), so it is excluded from standardized averages.

---

## 2. Rules for a Fair Four-Model Comparison

1. **Keep Event Boundaries Separate:** Never compare Kubernetes `Pod Ready` (Boundary A) against Docker or VM external `/health` (Boundary B) as if they measured the same event.
2. **Separate Three Resource Layers:** Always distinguish Application, Database, and Platform/Host RAM and disk. Never count full Guest OS or Minikube memory as Flask memory, and never count shared container images twice across Stage 2 and Stage 3.
3. **Distinguish Runtime Proofs from Config Analysis:** Label configuration findings (such as Docker's missing restart policy or VM single-port Nginx wiring) separately from executed runtime measurements.
4. **Account for Multi-Host Execution:** Stages 1–4 ran across different laptops and VMs. Small timing differences may reflect hardware speed, whereas structural differences (gigabyte OS disk vs. megabyte container images, or 1-command `kubectl scale` vs. manual config edits) reflect genuine architectural trade-offs.

---

## 3. What the Verified Evidence Proves Today

Strictly grounded in verified captures, repository configurations, and OCI archive inspection:
- **Platform Memory Overhead Dominates on a VM (Stage 1):** The Flask/Gunicorn `app.service` uses **`57.5 MiB`** (`EV-S1-03`) inside a **`1.3 GiB`** idle Kali VM (`EV-S1-02`). Almost all memory goes to the guest OS and supporting services, proving why three-layer accounting is essential.
- **Container Images Are Far Smaller Than a Full Guest OS Disk (Partial):** Stage 2 container images total **`871 MB`** (`204 MB` app + `667 MB` DB in `EV-S2-01`; the exported Dec 10 v2 archive `lab-booking-1.0.tar` is **`50.09 MB`** compressed / **`142.80 MB`** uncompressed), compared to **`23 GiB`** used on the Stage 1 VM root filesystem (`EV-S1-02`). Full host-level comparisons remain limited because `docker system df -v`, Minikube cluster disk, and Stage 4 VM disk are not available.
- **Container Warm Starts Are Repeatable (Stage 2):** Docker `web` restarts reached `/health == ok` in **`1.69 s`** on average with only `0.09 s` spread across three trials (`EV-S2-01`).
- **Kubernetes Simplifies Scaling and Pod Recovery (Stages 3 & 4):** Scaling from 2 to 4 replicas takes **`1` command** (`kubectl scale deployment lab-booking --replicas=4`, verified in `EV-S3-01` and `EV-S4-06`) with automatic Service load balancing, whereas config analysis of `vm/app.service`, `vm/nginx-app.conf`, `docker/run-stage2.sh`, and `docker-compose.yml` shows single-port wiring requiring manual multi-service or proxy edits. Both Kubernetes and Hybrid also automatically recreate deleted Pods (`EV-S3-01`, `EV-S4-05`), while Stage 1 supervises process crashes locally via `systemd Restart=always` (`EV-S1-03`).

---

## 4. Analytical Limitations

Because 9 of the 24 Table 7 cells are `NOT AVAILABLE` (and 13 are `VERIFIED WITH LIMITATION`), this study deliberately **does not declare an overall fastest or lowest-memory deployment model**. Additionally, historical screenshots span three application versions (v1 in Stages 1–2, v1.5 in Stage 4, and v2 in `db/schema.sql` and `lab-booking-1.0.tar`), and no stage has an archived before-and-after database-restart persistence capture.
