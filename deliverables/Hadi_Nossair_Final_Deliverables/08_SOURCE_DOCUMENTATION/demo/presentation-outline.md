# LABBOOK — Presentation Deck Outline (17 Slides, 16:9)

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Measurement Coordination, and Demonstration)  
**Deliverables:**
- PowerPoint Deck: `deliverables/LABBOOK_Final_Presentation.pptx` (**17 slides**, 16:9 widescreen, full 6-part PowerPoint speaker notes embedded on every slide)
- Companion Speaker Guide: `docs/demo/team-speaker-guide.md` and `deliverables/LABBOOK_Team_Speaker_Guide.pdf`

**Story Arc:** Cover → Why Deployment Choices Matter → Project Overview → System Architecture → Four Deployment Stages (VM, Docker, Kubernetes, Hybrid) → Technical Comparison & Table 7 → Five Dedicated Team Contribution Slides → Challenges & Solutions → Lessons Learned → Conclusion & Future Improvements.

---

## 1. Presentation Timing & Speaker Policy

| Format | Total Deck Time | Pace per Slide | Live Demo Allocation | Best Use |
|---|---:|---:|---|---|
| **Mode A — Standard Group Presentation (Slides + Brief Q&A)** | **11–13 min** | `~35–45 s/slide` | Separate demo slot or 1 quick proof | Full technical story + every member presents their own contribution slide cleanly |
| **Mode B — Extended Technical Walkthrough + Live Demo** | **14–16 min** | `~45–55 s/slide` | `11.5 min` standalone walkthrough (`docs/demo/demo-script.md`) | Deep examiner Q&A across architecture, Table 7 limits, and live commands |

**Speaker Assignment Rule:**
- **Slides 10–14 (Individual Contribution Slides)** belong directly to each verified named team member (**Yousef Hany**, **Abdullah**, **Amina / Omnia**, **Mahmoud Mohamed**, **Hadi**).
- **Slides 1–9 and 15–17 (Technical & Closing Slides)** use neutral presenter labels (`Presenter Slot`) so the team can confirm who speaks on each shared slide before grading without guessing assignments.

---

## 2. Slide-by-Slide Architecture (17 Slides)

| Slide | Section Label | Headline | Primary Visual (Strictly Labeled) | Key Takeaway on Slide | Est. Time |
|---:|---|---|---|---|---:|
| **01** | `00 · COVER` | **LABBOOK — One Service. Four Ways.** | `[Conceptual Illustration — AST-01]` `01-labbook-hero.png` | One university lab booking service evaluated honestly across VM, Docker, Kubernetes, and Hybrid. | `0:30` |
| **02** | `01 · THE PROBLEM` | **Why Deployment Choices Matter** | `[Conceptual Illustration — AST-02]` `02-laboratory-environment.png` | Writing working code is only half the job—how you package, run, restart, and scale it shapes reliability and effort. | `0:40` |
| **03** | `02 · PROJECT OVERVIEW` | **What LabBook Does** | `[Verified Execution — EV-S2-04]` `docs/stage2/error.png.png` + clean workflow diagram | LabBook stops double-booking at the database layer (`one_booking_per_slot`) and evolved honestly across v1, v1.5, and v2. | `0:45` |
| **04** | `03 · SYSTEM ARCHITECTURE` | **Application, Database, and Deployment Layers** | `[Conceptual Illustration — AST-07]` `07-four-deployment-models.png` | The core stack stays simple (Flask + Gunicorn + PostgreSQL + `/health`); only hosting, networking, and orchestration change. | `0:45` |
| **05** | `04 · STAGE 1 — VM` | **Stage 1: Virtual Machine Deployment** | `[Verified Execution]` `EV-S1-03` (`image-3.png`) & `EV-S1-01` (`image.png`) | Running everything inside one Linux VM is familiar and self-heals Gunicorn (`systemd`), but carries full guest OS overhead (`1.3 GiB` RAM, `23 GiB` disk). | `0:50` |
| **06** | `05 · STAGE 2 — DOCKER` | **Stage 2: Docker Containers Deployment** | `[Verified Execution]` `EV-S2-02` (`docker_ps.png.png`) & `EV-S2-01` (`Screenshot 2026-12-06 205210.png`) | Docker splits app and database cleanly on `labnet`, starts in `1.69 s` (3-trial avg), and packages the app for Kubernetes. | `0:50` |
| **07** | `06 · STAGE 3 — KUBERNETES` | **Stage 3: Kubernetes (Minikube) Deployment** | `[Verified Execution — EV-S3-01]` `docs/stage 3/Screenshot 2026-12-12 000156.png` | Kubernetes adds automated Pod self-healing and verified 1-command scaling (`2 → 4 → 2`) without changing app code. | `0:50` |
| **08** | `07 · STAGE 4 — HYBRID` | **Stage 4: Hybrid Deployment (K8s + VM DB)** | `[Verified Execution]` `EV-S4-02` (`pods-running.png`) & `EV-S4-03` (`hybrid-booking.png`) | Moving only `DB_HOST` connects stateless Kubernetes Pods to stateful PostgreSQL on an external VM—matching real cloud patterns. | `0:50` |
| **09** | `08 · TECHNICAL COMPARISON` | **Comparing the Four Models (Table 7 Results)** | Independent Table 7 + `[Verified Data]` Stage 2 warm-start & image-size chart | Only verified data is charted; 9 missing runtime cells are stated openly so no premature overall winner is claimed. | `1:00` |
| **10** | `09 · TEAM · 1/5` | **Yousef Hany — Repo Maintainer, Stage 1 VM & Integration** | `[Verified Execution — EV-S1-03]` + 17 Git commits (`979518b`–`bb9ec6b`, `b3bfb61`) | Maintained the repository, built Stage 1 VM configs/captures, packaged `lab-booking-1.0.tar`, and handled shared merges onto `main`. | `0:45` |
| **11** | `09 · TEAM · 2/5` | **Abdullah — Stage 2 Docker Container Engineer** | `[Verified Execution — EV-S2-03]` + commit `7f4196f` & `docs/docker-setup.md` | Containerized the Flask app and PostgreSQL on `labnet` with `pgdata` persistence and prepared the Stage 2→3 image handoff. | `0:45` |
| **12** | `09 · TEAM · 3/5` | **Amina / Omnia — Stage 3 Kubernetes Owner *(Documented)*** | `[Verified Execution — EV-S3-01]` + `k8s/stage3/` & `docs/k8s-setup.md L3` | Designated Stage 3 owner in `docs/k8s-setup.md` (`Deployment`, `Service`, `ConfigMap`, `Secret`); Git authorship not independently verified. | `0:45` |
| **13** | `09 · TEAM · 4/5` | **Mahmoud Mohamed — Stage 4 Hybrid Engineer & Reviewer** | `[Configuration Verified — EV-S4-01]` + `[Verified Execution — EV-S4-05]` + commit `f797635` | Built the complete Stage 4 Hybrid manifest, diagram, guide, v1.5 UI updates, and all five Stage 4 execution screenshots. | `0:45` |
| **14** | `09 · TEAM · 5/5` | **Hadi — Documentation, Measurements & Demonstration** | `[Conceptual Illustration — AST-08]` + verified Hadi deliverables inventory | Audited all evidence, built independent Table 7, authored the 8-page report, 12 visual assets, 17-slide deck, and Team Speaker Guide. | `0:45` |
| **15** | `10 · CHALLENGES` | **Challenges Encountered & Engineering Solutions** | Crisp 6-row verified problem/resolution matrix (`problems-and-resolutions.md`) | Every real deployment issue—from Apache `:80` and Windows CRLF to Minikube dual-network bugs—is logged with honest root-cause status. | `0:45` |
| **16** | `11 · LESSONS LEARNED` | **Key Engineering Lessons Learned** | `[Conceptual Illustrations — AST-10, AST-11]` `10-self-healing.png` & `11-scalability.png` | Config separation, DB-level rules, fair 3-layer metrics, and clean secret hygiene matter just as much as writing application code. | `0:40` |
| **17** | `12 · CONCLUSION` | **Conclusion & Future Improvements** | `[Conceptual Illustration — AST-12]` `12-engineering-future.png` | We proved portable container packaging, DB integrity, and 1-command scaling—and mapped four clear steps to finish full live benchmarking. | `0:35` |

---

## 3. Built-In Presenter Guidance Layer

Every single slide in `deliverables/LABBOOK_Final_Presentation.pptx` embeds structured PowerPoint **Speaker Notes** with six sections:
1. **WHAT THIS SLIDE MEANS** — Plain-English summary.
2. **WHAT TO SAY** — Natural 30–60 second speaking script.
3. **IMPORTANT TECHNICAL DETAILS** — Simple explanations of every tool/term on the slide.
4. **WHAT THE EXAMINER MAY ASK** — Two to three realistic technical questions.
5. **SIMPLE ANSWERS** — Short, evidence-checked answers.
6. **TRANSITION** — One bridge sentence leading smoothly to the next slide or speaker.

Full printable speaker guidance is also published in `docs/demo/team-speaker-guide.md` and `deliverables/LABBOOK_Team_Speaker_Guide.pdf`.
