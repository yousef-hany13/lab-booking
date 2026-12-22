# LABBOOK — 8-Page A4 Technical Report Outline

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Demonstration, and Measurement Coordination)  
**Export Deliverable:** `deliverables/LABBOOK_Final_Report.pdf` (8 A4 pages, Swiss grid editorial layout)  
**Writing Standard:** Simple, direct, clear academic English. All 12 conceptual illustrations (`AST-01`–`AST-12`) are verified and clearly labeled `[Conceptual Illustration]`; real project captures are labeled `[Verified Execution]`.

---

## Page-by-Page Structure (8 A4 Pages)

| Page | Section | Visuals & Sequential Figures | Core Technical Focus |
|---:|---|---|---|
| **1** | **Cover, Abstract & Project Objectives** | `Figure 1 [Conceptual Illustration — AST-01]` (`01-labbook-hero.png`) | Project overview, executive abstract, four clear project objectives, and repository metadata. |
| **2** | **1. System Architecture & Four Deployment Models** | `Figure 2 [Conceptual Illustration — AST-07]` (`07-four-deployment-models.png`) | Flask + Gunicorn + PostgreSQL architecture, atomic unique-index conflict guard (`one_booking_per_slot`), 12-Factor portability vs. historical v1/v1.5/v2 version evolution, Docker (`Python 3.12.16` / `PostgreSQL 16`) vs. unconfirmed VM versions, and 4-topology table. |
| **3** | **2. Stage 1 (VM) & Stage 2 (Docker) Evidence** | `Figure 3 [Verified Execution — EV-S1-03]` · `Figure 4 [Verified Execution — EV-S2-02]` · `Figure 5 [Verified Execution — EV-S2-04]` | Verified VM `systemd` recovery and RAM/disk captures (`EV-S1-01`–`03`), verified Docker `web`/`db` containers, duplicate rejection, `1.69 s` startup mean, `871 MB` images, and `lab-booking-1.0.tar` v2 OCI inspection (`EV-ARC-01`). |
| **4** | **3. Stage 3 (Kubernetes / Minikube) Evidence** | `Figure 6 [Conceptual Illustration — AST-05]` · `Figure 7 [Verified Execution — EV-S3-01]` | Declarative `Deployment` (2 replicas, `/health` `readinessProbe`), `NodePort 30080` + `port-forward 8081`, `ConfigMap` + imperative `Secret`, and verified Secret injection, self-healing, and `2 → 4 → 2` scaling in `EV-S3-01`. |
| **5** | **4. Stage 4 (Hybrid Deployment) Evidence** | `Figure 8 [Conceptual Illustration — AST-06]` · `Figure 9 [Verified Execution — EV-S4-02]` · `Figure 10 [Verified Execution — EV-S4-03]` | Stateless Kubernetes Pods connected to a stateful VM PostgreSQL database (`:5432`), verified `DB_HOST: 192.168.119.144`, v1.5 UI, `EV-S4-04`–`06` notes, VM IP/OS discrepancy, and `pg_hba.conf` security note. |
| **6** | **5. Measurement Methodology & Independent Table 7** | `Figure 11 [Conceptual Illustration — AST-08]` + Verified Stage 2 Data Chart (`EV-S2-01`) | Standardized 3-trial rules, Boundary A (`Pod Ready`) vs. Boundary B (`/health`), 3-layer RAM/disk accounting, invalid-method exclusions, complete 24-cell Table 7 (`VERIFIED`, `VERIFIED WITH LIMITATION`, `NOT AVAILABLE`), and verified Stage 2 plot. |
| **7** | **6. Comparative Analysis, Limitations & Problems Solved** | `Figure 12 [Conceptual Illustration — AST-10]` · `Figure 13 [Conceptual Illustration — AST-11]` | Evidence-based comparison (RAM layers, disk contrast, warm starts, 1-command scaling vs. manual edits), honest Evidence Availability & Limitations box, and condensed Problems & Resolutions table (redacted security advisories). |
| **8** | **7. Conclusion, Contributions, AI Disclosure & References** | `Figure 14 [Conceptual Illustration — AST-12]` | Clear evidence-based conclusion, concise Git-verified contributions summary, honest AI disclosure, 3-minute backup video status, and 6 verified technical references. |
