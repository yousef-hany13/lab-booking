# LABBOOK — Team Contributions, Repository History & AI Disclosure

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Coordinator:** Hadi Nossair (Documentation, Measurement Coordination, and Demonstration)  
**Verification Policy:** Every statement below is grounded strictly in verifiable Git history across all repository branches (`main`, `origin/stage2-docker`, `origin/stage3-k8s`, `origin/stage4-hybrid`), setup guides, and original screenshots. Where Git authorship is shared or does not independently match a documented stage owner, that distinction is stated plainly. Student IDs, hours, and percentage splits are never invented.

---

## 1. Verified Git History Across All Branches (19 Commits Total)

| Git Author | Branches & Commits | Verified Commit Scope (`git log --all --stat`) |
|---|---:|---|
| **`yousef` / `Yousef Hany`** (`yousef1980hany@gmail.com`) | **17 commits** (`16` on `main` + `b3bfb61` on `origin/stage3-k8s`) | Created repo (`979518b`) and `structure.md` (`a9a6217`); committed Stage 1 VM configs, guide & captures (`61188ba`, `ce48129`, `745406d`, `779e7b7`); integrated Stage 2 configs & captures (`6b8b574`, `8f8a927`, `dcdbd40`); committed v2 templates/schema (`3b76a71`, `f34c298`, `dfd18a4`); committed `lab-booking-1.0.tar` (`c730c22`); committed Stage 3 manifests & guide on `stage3-k8s` (`b3bfb61`); integrated Stages 3–4 files, `RUN_GUIDE.md` & overview docs onto `main` (`bb9ec6b`, `2026-12-21`). Opened PR `#2` (still open). |
| **`abdallah240100184`** (`abdallahsaad2007@gmail.com`) | **1 commit** (`7f4196f` on `main` & `origin/stage2-docker`) | Committed `files (1).zip` (`2026-12-07`), containing `Stage2_Docker_Package.zip` (`docker/Dockerfile`, `docker/run-stage2.sh`, `.dockerignore`, `docs/docker-setup.md`; archive removed in `8f8a927` after files were unpacked). |
| **`Mahmoud Mohamed`** (`mahmoud.mohamed100020@gmail.com`) | **1 commit** (`f797635` on `origin/stage4-hybrid`) | Committed Stage 4 Hybrid model (`2026-12-19`, `9` files, `+359/-30`): `hybrid/app-deployment-hybrid.yaml`, `hybrid/explanation.md`, `hybrid/architecture-diagram.png` (`EV-S4-01`), v1.5 UI updates in `app/app.py`, and all five Stage 4 execution screenshots (`EV-S4-02`–`EV-S4-06`). Later integrated onto `main` in `bb9ec6b`. |
| **Hadi Nossair** *(branch `docs/hadi-visual-assets`)* | *Dedicated docs branch* | Created all 12 conceptual visual assets (`docs/assets/`), visual system guide (`docs/editorial/`), evidence index & problems log (`docs/evidence/`), independent Table 7 & measurement suite (`docs/measurements/`), 8-page technical report & PDF (`docs/report/`, `deliverables/`), upgraded 17-slide presentation with full speaker notes, live demo script, 3-minute backup video script, Team Speaker Guide PDF, and the complete personal submission package (`deliverables/Hadi_Nossair_Final_Deliverables/`). |

---

## 2. Verified Member-to-Role & Presentation Slide Map (5 Named Team Members)

Repository commits, setup guides, and original screenshots reference **five named team members**. Each member receives one dedicated contribution slide in `deliverables/LABBOOK_Final_Presentation.pptx` (Slides 10–14).

| Slide | Verified Name / Reference | Verified Role | Direct Evidence in Repository | Verification Status & Accuracy Note | Student ID / % / Sign-Off |
|---:|---|---|---|---|---|
| **Slide 10** | **Yousef Hany** | Repository Maintainer, Stage 1 VM & Cross-Stage Integration | 17 Git commits (`979518b`–`bb9ec6b`, `b3bfb61`); PR `#2`; `vm/app.service`, `vm/nginx-app.conf`, `docs/vm-setup.md`; student name in `EV-S1-01`; `youse@yousef` terminal in `EV-S2-02`, `EV-S3-01` | **Verified in Git.** Stage 2–4 merges onto `main` (`6b8b574`, `b3bfb61`, `bb9ec6b`) are labeled **Shared Integration** with stage owners. | Unconfirmed (for group D7 form) |
| **Slide 11** | **Abdullah** *(Git: `abdallah240100184`)* | Stage 2 — Docker Container Engineer | Named *"Container engineer: Abdullah"* in `docs/docker-setup.md L1`; commit `7f4196f` (`Stage2_Docker_Package.zip`); booking name `abdallah` in `EV-S2-03` | **Verified in Git & Docs.** Unpacking/integration onto `main` (`6b8b574`) and terminal capture `EV-S2-02` (`youse@yousef`) reflect **Shared Contribution**. | Unconfirmed (for group D7 form) |
| **Slide 12** | **Amina / Omnia** *(spelling variant in repo)* | Stage 3 — Kubernetes (Minikube) Owner *(Documented Role)* | Named **`Owner: Amina`** in `docs/k8s-setup.md L3` and `docs/docker-setup.md L148`; named `omnia` in `docs/docker-setup.md L140`; Stage 3 manifests in `k8s/stage3/` & `EV-S3-01` | **Contribution Not Independently Verified in Git Authorship.** No commit is authored under Amina/Omnia's own Git account (`b3bfb61` & `bb9ec6b` committed via `yousef`; `EV-S3-01` shows `youse@yousef`). Exact name spelling (`Amina` vs. `Omnia`) requires team confirmation. | Unconfirmed (for group D7 form) |
| **Slide 13** | **Mahmoud Mohamed** | Stage 4 — Hybrid Deployment Engineer & PR Reviewer | Full name & commit **`f797635`** on `origin/stage4-hybrid` (`9` files, `+359/-30`); named Stage 4 owner in `docs/k8s-setup.md L51` & PR reviewer in `docs/docker-setup.md L189`; Windows path `C:\Users\mahmo\...` & bookings in `EV-S4-01`–`EV-S4-06` | **Verified in Git & Captures.** Files from `f797635` were subsequently integrated onto `main` in `bb9ec6b` (**Shared Integration**). | Unconfirmed (for group D7 form) |
| **Slide 14** | **Hadi Nossair** | Documentation, Measurement Coordination & Demonstration | Named report & measurement coordinator (`Hadi`) in `docs/docker-setup.md L175`; full name confirmed directly by author; created entire isolated documentation, visual asset, Table 7, report, presentation, speaker-guide, and final submission PDF package on branch `docs/hadi-visual-assets` | **Verified Identity & Branch Deliverables.** Strictly isolated from Stages 1–4 implementation files and protected files. | Unconfirmed (for group D7 form) |

---

## 3. Verified Repository Timeline (`git log --all`)

| Week | Verified Repository Milestones | Hours Logged |
|---|---|---|
| **Week 1** (`2026-11-23 – 2026-11-29`) | Repo created (`979518b`); `structure.md` added (`a9a6217`); Stage 1 VM configs, guide & screenshots committed (`61188ba`); duplicate crops `image-1/4/5.png` removed (`ce48129`). | Unconfirmed |
| **Week 2** (`2026-11-30 – 2026-12-06`) | `docs/vm-setup.md` edited (`745406d`); Stage 2 3-trial startup capture taken (`2026-12-06`, `EV-S2-01`). | Unconfirmed |
| **Week 3** (`2026-12-07 – 2026-12-13`) | Abdullah uploaded `files (1).zip` (`7f4196f`); Stage 2 Docker configs & captures committed (`6b8b574`); v2 templates, schema, Compose & `.gitattributes` added (`3b76a71`–`dcdbd40`); `lab-booking-1.0.tar` built (`2026-12-10`) & committed (`c730c22`); PR `#2` opened (`2026-12-11`); Stage 3 manifests & guide pushed on `origin/stage3-k8s` (`b3bfb61`) and `EV-S3-01` captured (`2026-12-12`). | Unconfirmed |
| **Week 4** (`2026-12-14 – 2026-12-22`) | Mahmoud Mohamed committed Stage 4 Hybrid model & screenshots (`f797635` on `origin/stage4-hybrid`, `2026-12-19`); Stages 3–4 manifests, captures, `RUN_GUIDE.md` & overview files integrated onto `main` (`bb9ec6b`, `2026-12-21`); Hadi completed final documentation, 12 visual assets, independent Table 7, 8-page PDF report, upgraded 17-slide PPTX with speaker notes, and Team Speaker Guide PDF (`docs/hadi-visual-assets`, `2026-12-22`). | Unconfirmed |

---

## 4. AI Usage Disclosure

| Area | Tool Type | Exact Scope of Assistance | Verification & Integrity Boundary |
|---|---|---|---|
| **Conceptual Editorial Visuals** | AI Image Generation | Created all 12 conceptual 16:9 illustrations in `docs/assets/images/` (`AST-01`–`AST-12`) | Every image inspected visually for zero embedded text, numbers, or logos; labeled `[Conceptual Illustration]` everywhere and never presented as deployment proof. |
| **Documentation, Slides & Speaker Guide** | AI Engineering Assistant | Read-only repository and Git audit across all branches, evidence indexing, calculation verification, plain-English editing, and Python PDF/PPTX layout + speaker-note generation | Every technical fact checked against repository files, OCI archive, and screenshots; zero numbers or member roles invented; zero protected files touched. **AI did not execute any deployment, capture any screenshot, or verify any live server.** |
| **Stages 1–4 Implementation** | External disclosure required by stage authors | Not recorded in repository | Individual stage engineers must declare any AI tools used (or state "None") before final group D7 sign-off. |
