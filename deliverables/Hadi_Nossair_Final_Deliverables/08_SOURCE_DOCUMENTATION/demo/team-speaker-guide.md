# LABBOOK — Team Speaker Guide & Presenter Handbook

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Coordinator:** Hadi Nossair (Documentation, Measurement Coordination, and Demonstration)  
**Companion Files:** `deliverables/LABBOOK_Final_Presentation.pptx` (17 slides with matching embedded PowerPoint speaker notes) and `deliverables/LABBOOK_Team_Speaker_Guide.pdf` (printable A4 PDF).

> **How to Use This Guide:** Every student can present directly from their slide without memorizing long paragraphs. Keep your eyes on the audience, use the short cues on the slide, and glance at the 30–60 second spoken script and examiner Q&A below when preparing.

---

## 1. Presentation Order, Ownership & Time Schedule (~12.5 Minutes Total)

**Speaker Assignment Policy:** Individual contribution slides (**Slides 10–14**) belong to each verified named team member. Shared technical, comparison, and closing slides (**Slides 1–9, 15–17**) use neutral presenter slots so the group can finalize speaking assignments cleanly before grading.

| Slide | Section | Slide Title | Assigned Owner / Slot | Est. Time |
|---:|---|---|---|---:|
| **01** | `00 · COVER` | LABBOOK — One Service. Four Ways. | Opening Presenter (Neutral Slot) | `0:30` |
| **02** | `01 · THE PROBLEM` | Why Deployment Choices Matter | Presenter Slot (Problem Framing) | `0:40` |
| **03** | `02 · PROJECT OVERVIEW` | What LabBook Does & Version History | Presenter Slot (Application Overview) | `0:45` |
| **04** | `03 · SYSTEM ARCHITECTURE` | Application, Database & Deployment Layers | Presenter Slot (Architecture) | `0:45` |
| **05** | `04 · STAGE 1 — VIRTUAL MACHINE` | Stage 1: Virtual Machine Deployment | Presenter Slot (Stage 1 VM) | `0:50` |
| **06** | `05 · STAGE 2 — DOCKER CONTAINERS` | Stage 2: Docker Containers Deployment | Presenter Slot (Stage 2 Docker) | `0:50` |
| **07** | `06 · STAGE 3 — KUBERNETES` | Stage 3: Kubernetes (Minikube) Deployment | Presenter Slot (Stage 3 Kubernetes) | `0:50` |
| **08** | `07 · STAGE 4 — HYBRID DEPLOYMENT` | Stage 4: Hybrid Deployment (K8s + VM DB) | Presenter Slot (Stage 4 Hybrid) | `0:50` |
| **09** | `08 · TECHNICAL COMPARISON` | Technical Comparison & Independent Table 7 | Presenter Slot (Measurements & Table 7) | `1:00` |
| **10** | `09 · TEAM CONTRIBUTIONS · 1 OF 5` | Yousef Hany — Repo Maintainer, Stage 1 VM & Integration | Yousef Hany (Verified Member Slide) | `0:45` |
| **11** | `09 · TEAM CONTRIBUTIONS · 2 OF 5` | Abdullah — Stage 2 Docker Container Engineer | Abdullah (Verified Member Slide) | `0:45` |
| **12** | `09 · TEAM CONTRIBUTIONS · 3 OF 5` | Amina / Omnia — Stage 3 Kubernetes Owner (Documented) | Amina / Omnia (Documented Stage 3 Owner) | `0:45` |
| **13** | `09 · TEAM CONTRIBUTIONS · 4 OF 5` | Mahmoud Mohamed — Stage 4 Hybrid Engineer & Reviewer | Mahmoud Mohamed (Verified Member Slide) | `0:45` |
| **14** | `09 · TEAM CONTRIBUTIONS · 5 OF 5` | Hadi Nossair — Documentation, Measurements & Demonstration | Hadi Nossair (Verified Member Slide) | `0:45` |
| **15** | `10 · CHALLENGES & SOLUTIONS` | Challenges Encountered & Engineering Solutions | Presenter Slot (Challenges & Security) | `0:45` |
| **16** | `11 · LESSONS LEARNED` | Key Engineering Lessons Learned | Presenter Slot (Lessons Learned) | `0:40` |
| **17** | `12 · CONCLUSION & FUTURE WORK` | Conclusion & Future Improvements | Closing Presenter (Neutral Slot) | `0:35` |

**Total Estimated Speaking Time:** **12 minutes 25 seconds** (fits cleanly inside a 12–15 minute presentation window, leaving 3–5 minutes for examiner Q&A or a focused live check from `docs/demo/demo-script.md`).

---

## 2. Quick Podium Delivery Tips for Students

- **Read the slide headline first, then speak naturally:** Do not read bullet points word for word—use the slide as your visual anchor and speak in plain sentences.
- **Distinguish conceptual visuals from execution screenshots:** If an examiner asks about an editorial diagram, point out its `[Conceptual Illustration]` tag; cite `[Verified Execution]` screenshots (`EV-S1-01`–`EV-S4-06`) as proof.
- **Stay honest about evidence limits:** Never claim all four stages ran identical code (explain `v1`, `v1.5`, `v2`), never claim `0.37 s` or Pod `AGE 16s` as benchmarks, and state clearly why 9 Table 7 cells remain `Not available`.
- **Smooth handoffs:** Always speak the one-sentence **Transition** at the end of your slide so the next teammate starts without awkward pauses.

---

## 3. Slide-by-Slide Speaker Guidance (All 17 Slides)

### Slide 01 — LABBOOK — One Service. Four Ways.
**Section:** `00 · COVER` | **Owner / Slot:** Opening Presenter (Neutral Slot) | **Est. Time:** `0:30`  
**Visible Slide Takeaway:** *One university laboratory booking service deployed and evaluated honestly across VM, Docker, Kubernetes, and Hybrid architectures.*

#### 1. What This Slide Means
This cover slide introduces our CET322 Cloud Computing project: one lab booking web service deployed in four different ways so we can see how hosting choices change reliability, scaling, and maintenance.

#### 2. What to Say (~30–60 Seconds)
> "Good morning everyone. Today we are presenting LabBook: One Service, Four Ways, our course project for CET322 Introduction to Cloud Computing. LabBook is a web application that lets university students reserve shared laboratory benches and equipment without double-booking. Instead of stopping at one server setup, our team deployed this service across four infrastructure models: a Virtual Machine, Docker containers, Kubernetes on Minikube, and a Hybrid model combining Kubernetes with a VM database. Everything we show today uses verified captures from our repository, and we will be transparent about both what we proved and what measurements still require live runs."

#### 3. Important Technical Details
- Core stack: Python Flask web app served by Gunicorn WSGI server, backed by a PostgreSQL relational database.
- Four deployment stages: Stage 1 Virtual Machine, Stage 2 Docker Containers, Stage 3 Kubernetes (Minikube), Stage 4 Hybrid (Kubernetes app + VM PostgreSQL).
- Visual policy: Conceptual editorial illustrations (labeled [Conceptual Illustration]) frame the story, while real terminal and browser screenshots (labeled [Verified Execution]) provide technical proof.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why deploy the same service four different ways instead of just picking Kubernetes first?* | Deploying across all four stages lets us compare real trade-offs step by step: VM setup overhead, Docker packaging speed, Kubernetes scaling, and Hybrid database isolation. |
| *Is the cover image a screenshot of your running application?* | No. As labeled at the bottom right, the cover is a conceptual editorial illustration. Every actual runtime screenshot in this deck is explicitly tagged Verified Execution with its repository path. |

#### 6. Transition
→ Let us start with why deployment choices matter for a simple university web service.

---

### Slide 02 — Why Deployment Choices Matter
**Section:** `01 · THE PROBLEM` | **Owner / Slot:** Presenter Slot (Problem Framing) | **Est. Time:** `0:40`  
**Visible Slide Takeaway:** *Writing working code is only half the engineering job—how you package, host, restart, and scale it decides how reliable the service really is.*

#### 1. What This Slide Means
This slide explains two connected problems: the real campus scheduling problem LabBook solves, and the cloud engineering problem of choosing the right way to run a web application.

#### 2. What to Say (~30–60 Seconds)
> "In university engineering labs, students share limited equipment like oscilloscopes, 3D printers, and workbenches. Without a central booking service, two students can book the same bench at the same time, causing delays and wasted lab hours. Building the booking website solves the scheduling problem, but in cloud computing a second problem immediately appears: how should we run it reliably? If the web process crashes, does it restart automatically? If traffic grows during exam week, how hard is it to run four copies? And if we recreate the server, do bookings stay safe? That is why we tested four deployment models side by side."

#### 3. Important Technical Details
- Shared lab resources: Electronics benches, network bench, oscilloscope, function generator, soldering station, 3D printer, and meeting room.
- Operational questions tested: startup behavior, memory and disk footprint, crash recovery, database persistence, and effort to scale to 4 copies.
- Core cloud principle: the same application code behaves very differently depending on whether it runs directly on a VM, inside containers, or inside an orchestrator.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why not just use a shared spreadsheet for lab bookings?* | A spreadsheet cannot enforce atomic concurrent booking rules, expose a health-check endpoint, or scale across multiple web servers safely. |
| *What makes scaling a booking app tricky compared to a static website?* | The web server can run as multiple stateless copies, but all copies must read and write one shared, consistent database so two users cannot reserve the same slot at the same millisecond. |

#### 6. Transition
→ Next, let us look closely at what LabBook does and how its codebase evolved during the project.

---

### Slide 03 — What LabBook Does & Version History
**Section:** `02 · PROJECT OVERVIEW` | **Owner / Slot:** Presenter Slot (Application Overview) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *LabBook blocks double-booking at the database level with one_booking_per_slot and evolved across three documented builds (v1, v1.5, and v2).*

#### 1. What This Slide Means
This slide shows the core features of the LabBook web application, how it guarantees conflict-free bookings, and an honest summary of the three code versions recorded in our repository.

#### 2. What to Say (~30–60 Seconds)
> "LabBook provides a straightforward booking workflow: a user picks a lab resource, a date, and a time slot, submits the form, and sees active reservations immediately. To guarantee that no two users can book the same slot—even when multiple web workers or Kubernetes Pods run at once—PostgreSQL enforces a partial unique index called one_booking_per_slot. On the right, you can see a verified Stage 2 screenshot where a duplicate booking is rejected cleanly. We also want to be completely honest about version history: our repository captures span three builds as the app matured over the semester—v1 plain HTML in Stages 1 and 2, v1.5 styled teal UI in Stage 4, and v2 with user roles and a JSON API packaged inside lab-booking-1.0.tar."

#### 3. Important Technical Details
- GET /health: lightweight endpoint returning HTTP 200 with body 'ok', used by VM checks, Docker timing loops, and Kubernetes readiness probes.
- Partial unique index (one_booking_per_slot): enforces unique (resource_id, slot_date, slot_time) where status = 'confirmed', so cancelled slots become bookable again.
- Three documented app builds: v1 (4 equipment items, 3 slots, plain HTML), v1.5 (styled teal grid, 4 items, 3 slots, no login), v2 (8 resources, 5 slots 08:00–18:00, Student/Staff/Admin roles, JSON API inside lab-booking-1.0.tar; note app/app.py on main is commented out).

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why didn't all four stages run the exact same app version?* | The team improved the UI and added roles during the semester while capturing stages on different dates. Once packaged as lab-booking:1.0, that container image runs across Docker, Kubernetes, and Hybrid without code edits—we document the historical v1, v1.5, and v2 builds transparently. |
| *What happens if two students click Reserve at the exact same millisecond?* | PostgreSQL executes the partial unique index check atomically inside the database transaction: one insert succeeds, and the second hits a unique-constraint conflict and shows an error message. |

#### 6. Transition
→ Now let us see how the application, database, and networking layers fit together across our four deployment models.

---

### Slide 04 — Application, Database & Deployment Layers
**Section:** `03 · SYSTEM ARCHITECTURE` | **Owner / Slot:** Presenter Slot (Architecture) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Separating database settings into environment variables lets the same web service design adapt from a single VM to containers, Kubernetes, and Hybrid.*

#### 1. What This Slide Means
This slide shows the overall architecture across all four stages, highlighting what stays the same (the core web/database stack) and what changes (packaging, networking, and orchestration).

#### 2. What to Say (~30–60 Seconds)
> "Across all four stages, the logical application stack stays simple and consistent: a Python Flask app runs behind Gunicorn on port 5000, talks to PostgreSQL on port 5432, and exposes /health. The key architectural rule is configuration separation: database host, port, user, and password come from environment variables rather than hardcoded strings. As we move left to right across the four models, the infrastructure changes step by step: Stage 1 puts everything inside one Linux VM behind Nginx; Stage 2 splits app and database into two Docker containers on bridge network labnet; Stage 3 places the app into Kubernetes Pods with ConfigMap and Secret; and Stage 4 points those Kubernetes Pods to PostgreSQL on an external VM."

#### 3. Important Technical Details
- Gunicorn WSGI server: runs 2 worker processes (-w 2) listening on port 5000 so Python Flask handles concurrent web requests cleanly.
- Environment variables: DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD (plus ADMIN_PASSWORD and SECRET_KEY in v2).
- Runtime version accuracy: Docker and the exported OCI archive lab-booking-1.0.tar are verified to run Python 3.12.16 and postgres:16; Stage 1 VM Python and PostgreSQL minor versions are not printed in the captured screenshots.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why do we use Gunicorn instead of Flask's built-in development server?* | Flask's built-in server is single-threaded for local testing only. Gunicorn is a production WSGI server that manages multiple worker processes safely under systemd or containers. |
| *What actually changes between Stage 3 and Stage 4 in the configuration?* | Only DB_HOST in ConfigMap lab-config changes—from the Stage 2 Docker database IP (172.18.0.2) to the external VM's IP address on port 5432. |

#### 6. Transition
→ Let us walk through each deployment stage in detail, starting with Stage 1 on a Virtual Machine.

---

### Slide 05 — Stage 1: Virtual Machine Deployment
**Section:** `04 · STAGE 1 — VIRTUAL MACHINE` | **Owner / Slot:** Presenter Slot (Stage 1 VM) | **Est. Time:** `0:50`  
**Visible Slide Takeaway:** *A single Linux VM with Nginx and systemd is familiar and automatically restarts Gunicorn, but carries full guest OS memory and disk overhead.*

#### 1. What This Slide Means
This slide explains how Stage 1 runs the entire service inside one Kali Linux virtual machine, what our screenshots verify, and which measurements are still unavailable.

#### 2. What to Say (~30–60 Seconds)
> "In Stage 1, everything runs inside a single Kali Linux virtual machine using VMware NAT networking. PostgreSQL runs locally inside the VM, Gunicorn runs the Flask app on localhost port 5000 managed by a systemd service, and Nginx listens on port 80 as a reverse proxy forwarding requests to Gunicorn. To test failure recovery, we killed Gunicorn with pkill. As shown in the top-right capture EV-S1-03, systemd immediately restarted app.service because Restart=always is configured, and the app used 57.5 megabytes of RAM inside a 1.3-gigabyte idle VM with 23 gigabytes used on the root disk. The bottom-right screenshot confirms host browser access at 192.168.92.128/bookings. Honestly, two limits remain: our single 0.37-second start test did not match the 3-trial method so we excluded it, and app restart does not prove database survival across a VM reboot."

#### 3. Important Technical Details
- Where app & DB run: Both Flask/Gunicorn (localhost:5000) and PostgreSQL (localhost:5432) run inside one Kali Linux guest OS (7.7 GiB RAM, 38 GiB disk).
- How started & checked: sudo systemctl enable --now app nginx postgresql; checked via systemctl status app and browser at http://192.168.92.128/bookings.
- Failure behavior: vm/app.service sets Restart=always, so Linux automatically restarts Gunicorn after pkill (verified in EV-S1-03), though recovery duration in seconds was not timed.
- Limitations: PostgreSQL cgroup RAM, separate app/DB disk sizes, Nginx status screenshot, standardized 3-trial startup, and DB-reboot persistence proof are not available.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why did you put Nginx in front of Gunicorn on the VM?* | Nginx handles standard HTTP port 80, shields Gunicorn on loopback 127.0.0.1:5000, and provides a clean place to add load balancing or TLS later. |
| *Why wasn't Stage 1's 0.37-second startup time accepted into Table 7?* | In EV-S1-02, that test ran only once, used systemctl start instead of restart, and checked curl's exit code rather than verifying that /health returned 'ok', so it is not comparable to Stage 2's three standardized trials. |
| *Doesn't EV-S1-03 prove database persistence on the VM?* | No. EV-S1-03 only proves that systemd restarted the Python Gunicorn process; it does not show bookings before and after restarting PostgreSQL or rebooting the VM. |

#### 6. Transition
→ Next, let us see how Stage 2 removes full VM overhead by splitting the service into two Docker containers.

---

### Slide 06 — Stage 2: Docker Containers Deployment
**Section:** `05 · STAGE 2 — DOCKER CONTAINERS` | **Owner / Slot:** Presenter Slot (Stage 2 Docker) | **Est. Time:** `0:50`  
**Visible Slide Takeaway:** *Docker isolates the web app and PostgreSQL on bridge network labnet, starts reliably in 1.69 seconds (3-trial average), and produces the portable image for Kubernetes.*

#### 1. What This Slide Means
This slide explains how Stage 2 packages the app into a container image, connects it to a PostgreSQL container with a named volume, and presents our verified timing and size results.

#### 2. What to Say (~30–60 Seconds)
> "In Stage 2, we replace the single virtual machine with two lightweight Docker containers connected through a private bridge network called labnet. The web container runs our custom image lab-booking:1.0 built from python:3.12-slim under a non-root user labuser and maps host port 8080 to container port 5000. The db container runs official postgres:16 and mounts a named volume called pgdata so booking data lives outside the container filesystem. Containers talk by container name—web connects to DB_HOST=db on port 5432. Across three verified warm-start trials in EV-S2-01, starting web until /health returned ok averaged 1.69 seconds, and the combined Dec 6 images totaled 871 megabytes. Config files confirm no restart policy is set, so stopped containers stay exited, while docker stats idle RAM and a runtime db-removal survival screenshot remain unavailable locally."

#### 3. Important Technical Details
- Image & archive facts: Dec 6 images (EV-S2-01) measured 204 MB (lab-booking:1.0) + 667 MB (postgres:16) = 871 MB. The Dec 10 exported v2 archive lab-booking-1.0.tar (EV-ARC-01) is 50.09 MB compressed / 142.80 MB uncompressed and runs Python 3.12.16.
- How started & checked: bash docker/run-stage2.sh or docker compose up -d --no-build; checked with docker ps (EV-S2-02), curl http://localhost:8080/health, and browser booking/error tests (EV-S2-03, EV-S2-04).
- Failure behavior: Neither run-stage2.sh nor docker-compose.yml sets a restart policy, so a stopped container remains stopped until manually restarted.
- Limitations: docker stats --no-stream (idle RAM), docker system df -v (volume/layer disk), runtime docker stop web capture, and runtime docker rm -f db volume-survival capture are not available because Docker Desktop's engine is stopped on this documentation workstation.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *What is the difference between a Docker image and a Docker container?* | An image like lab-booking:1.0 is a read-only template built from the Dockerfile; a container like web is a live running instance created from that image. |
| *Why did you run the app as non-root user labuser inside the container?* | Running as a non-root user follows container security best practices so that even if the web app were compromised, the process has limited privileges inside the container. |
| *Why is pgdata mounted as a named Docker volume?* | A container's writable layer disappears when the container is removed, whereas a named volume persists on the host so a recreated postgres:16 container can read the existing bookings. |

#### 6. Transition
→ Now let us see how Stage 3 hands that exact container image over to Kubernetes for automated recovery and one-command scaling.

---

### Slide 07 — Stage 3: Kubernetes (Minikube) Deployment
**Section:** `06 · STAGE 3 — KUBERNETES` | **Owner / Slot:** Presenter Slot (Stage 3 Kubernetes) | **Est. Time:** `0:50`  
**Visible Slide Takeaway:** *Kubernetes adds automatic Pod self-healing and verified 1-command scaling (2 → 4 → 2 replicas) using the same container image and externalized ConfigMap/Secret.*

#### 1. What This Slide Means
This slide shows how Stage 3 runs the containerized web app inside a Minikube Kubernetes cluster with two replicas, readiness checks, self-healing, and scaling.

#### 2. What to Say (~30–60 Seconds)
> "In Stage 3, we load the exported lab-booking-1.0.tar image directly into Minikube and manage it with four Kubernetes objects: a 2-replica Deployment, a NodePort Service on port 30080, a ConfigMap holding DB_HOST, and an imperative Secret holding DB_PASSWORD so passwords never appear in YAML files. For the database, Minikube attaches to Docker network labnet and connects to the Stage 2 postgres:16 container at 172.18.0.2:5432. Each Pod includes an HTTP readinessProbe on /health so traffic only reaches ready Pods. On the right, our verified terminal capture EV-S3-01 proves four things in one session: two running Pods with active port-forward on localhost:8081, DB_PASSWORD injected securely, automatic Pod replacement by the ReplicaSet after deleting a Pod, and one-command scaling from 2 to 4 Running Pods and back to 2. Startup timing, idle RAM, node disk, and a browser screenshot at localhost:8081 remain unavailable."

#### 3. Important Technical Details
- Cluster & manifests (k8s/stage3/): Minikube (--driver=docker --kubernetes-version=v1.31.0), Deployment lab-booking (2 replicas, imagePullPolicy: IfNotPresent), Service lab-booking-svc (NodePort 30080), ConfigMap lab-config, Secret db-secret.
- Why port-forward instead of minikube service --url: Attaching Minikube to a second Docker network (labnet) caused minikube service --url to fail with a 3-address error, so kubectl port-forward svc/lab-booking-svc 8081:5000 is used cleanly.
- Failure & scaling behavior: Deleting Pod l6zq5 triggered automatic creation of replacement Pod r7l6v; kubectl scale deployment lab-booking --replicas=4 brought 4/4 Pods to Running in 1 command.
- Limitations: Browser view, kubectl get svc output, DB persistence capture, timed startup/recovery seconds, idle RAM (--memory=3000 is an allocation cap, not usage), and Minikube node disk are not available.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *What component actually created the replacement Pod after kubectl delete pod?* | The Deployment's ReplicaSet controller continuously compares actual Pods against desired replicas (2) and immediately schedules a new Pod whenever one disappears. |
| *What does the readinessProbe on /health do?* | Kubernetes polls GET /health on port 5000 every 5 seconds; until a new Pod returns HTTP 200, lab-booking-svc will not route user traffic to it. |
| *Why didn't you put DB_PASSWORD inside configmap.yaml?* | ConfigMaps are for non-sensitive settings like DB_HOST. Creating db-secret imperatively via kubectl keeps credentials out of Git YAML files. |

#### 6. Transition
→ Finally, let us see how Stage 4 separates stateless compute from stateful data by combining Kubernetes with an external VM database.

---

### Slide 08 — Stage 4: Hybrid Deployment (K8s + VM DB)
**Section:** `07 · STAGE 4 — HYBRID DEPLOYMENT` | **Owner / Slot:** Presenter Slot (Stage 4 Hybrid) | **Est. Time:** `0:50`  
**Visible Slide Takeaway:** *Changing only DB_HOST connects stateless Kubernetes Pods to stateful PostgreSQL on an external VM—matching real-world production cloud separation.*

#### 1. What This Slide Means
This slide explains why Stage 4 splits the application and database across two platforms, how they communicate across the network, and what our screenshots verify and do not verify.

#### 2. What to Say (~30–60 Seconds)
> "Stage 4 brings the best parts of previous stages together in a Hybrid architecture. The Flask web app is stateless, so it runs as 2 replicas inside Kubernetes where scaling and self-healing are fast and automated. PostgreSQL is stateful, so it stays isolated on an external Linux VM listening on port 5432, protecting booking data from Pod restarts. Notice how clean the switch is: no application code changes—only DB_HOST in ConfigMap lab-config changes to the VM's IP address. Our top-right capture EV-S4-02 verifies two Running Pods configured with DB_HOST 192.168.119.144, and the bottom-right capture EV-S4-03 confirms the v1.5 interface served live through those Hybrid Pods. We also transparently note two limits: YAML lists 192.168.92.128 while captures used an Ubuntu VM at 192.168.119.144, and Pod AGE 16s in EV-S4-05 is not a valid timed recovery duration."

#### 3. Important Technical Details
- Network path: Browser → localhost:8081 (kubectl port-forward) → lab-booking-svc → 2 Flask Pods in Minikube → external VM PostgreSQL on port 5432 (listen_addresses='*', pg_hba.conf scram-sha-256).
- Verified captures (hybrid/screenshots/): EV-S4-02 (2 Running Pods + ConfigMap DB_HOST 192.168.119.144), EV-S4-03 (v1.5 booking grid), EV-S4-04 (2 bookings saved), EV-S4-05 (Pod replacement verified qualitatively), EV-S4-06 (1-command scale to 4 Pods; 2/4 Ready at 3s).
- Configuration drift noted honestly: hybrid/app-deployment-hybrid.yaml still contains 192.168.92.128 while the captured Ubuntu VM ran at 192.168.119.144.
- Limitations: Post-Pod-deletion browser reload and VM psql check, 4/4 Ready completion frame, and numeric startup/RAM/disk/recovery timing are not available.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why keep PostgreSQL on a VM instead of putting it inside Kubernetes too?* | Databases are stateful and sensitive to restarts and storage management. Keeping PostgreSQL on a dedicated VM—similar to managed cloud DB services like AWS RDS or Cloud SQL—isolates data safety from stateless app Pod churn. |
| *Why didn't you report 16 seconds from EV-S4-05 as the Hybrid recovery time?* | AGE 16s only shows how old the replacement Pod was when the user happened to type kubectl get pods; it does not measure exact elapsed seconds from deletion to service readiness. |
| *What security improvement is needed in Stage 4's PostgreSQL setup?* | hybrid/explanation.md currently allows 0.0.0.0/0 in pg_hba.conf for lab convenience; in production, that rule should be restricted strictly to the Minikube host subnet. |

#### 6. Transition
→ Now that we have seen all four architectures, let us compare them side by side using our evidence-checked Table 7.

---

### Slide 09 — Technical Comparison & Independent Table 7
**Section:** `08 · TECHNICAL COMPARISON` | **Owner / Slot:** Presenter Slot (Measurements & Table 7) | **Est. Time:** `1:00`  
**Visible Slide Takeaway:** *Two metrics are fully verified, thirteen are verified with documented limits, and nine remain unavailable without live runtimes—so we report facts honestly without guessing a winner.*

#### 1. What This Slide Means
This slide summarizes our independent Table 7 across all six metrics and four stages, explains what each metric means in plain English, and charts only verified measured numbers.

#### 2. What to Say (~30–60 Seconds)
> "To compare all four stages fairly, we created an independent, evidence-checked Table 7 using strict rules. First, we never mix different timing boundaries—we keep Pod Ready separate from external /health responses, and we excluded Stage 1's invalid single-run 0.37-second capture. Second, we separate memory and disk into three layers—Application, Database, and Platform—so we never confuse a 1.3-gigabyte VM or a Minikube allocation cap with Flask's own memory. Look at the verified data on the right: Stage 2 Docker started consistently across three trials averaging 1.69 seconds, and combined container images totaled 871 megabytes versus 23 gigabytes on the Stage 1 VM root disk. For scaling to four copies, Kubernetes and Hybrid take just 1 command, whereas VM and Docker configs require manual port or reverse-proxy edits. Nine cells remain Not Available because live VM, Docker, and Minikube runtimes are not active on our documentation machine, so we do not declare an artificial overall winner."

#### 3. Important Technical Details
- Plain-English metric meanings: Startup Time = seconds from start command to healthy response (3 trials); Idle RAM = memory used with no active traffic across App/DB/Platform layers; Disk Footprint = storage used by app, DB, and host; Fault Behavior = what happens when stopped; DB Persistence = whether bookings survive a DB/host restart; Effort for 4 Copies = commands and config edits needed to run 4 balanced app instances.
- Table 7 classification totals (24 cells): 2 VERIFIED (Stage 2 startup 1.69 s; Stage 3 1-command scaling), 13 VERIFIED WITH LIMITATION, 9 NOT AVAILABLE, 0 NOT APPLICABLE.
- Chart sources: Only verified measured values from EV-S2-01 (1.72, 1.63, 1.71 s → 1.69 s; 204 + 667 = 871 MB) and EV-ARC-01 (50.09 MB compressed tar / 142.80 MB uncompressed).

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why didn't you put Stage 1's 1.3 GiB RAM next to Minikube's 3000 MB in a bar chart?* | Because 1.3 GiB in EV-S1-02 is real measured VM memory from free -h, whereas --memory=3000 in docs/k8s-setup.md is only a startup cap passed to minikube start, not actual measured idle RAM. |
| *What does 'Verified with Limitation' mean in Table 7?* | It means we have real evidence for part of the cell—for example, Stage 1 App RAM (57.5 MiB) and VM RAM (1.3 GiB) are measured, while PostgreSQL's own memory is missing. |
| *What would it take to fill the 9 remaining Not Available cells?* | Running the exact read-only and 3-trial measurement scripts in docs/measurements/methodology.md on machines with active VM, Docker Desktop, and Minikube runtimes. |

#### 6. Transition
→ Next, each member of our team will present their specific role, real technical contribution, and evidence, starting with Yousef Hany.

---

### Slide 10 — Yousef Hany — Repo Maintainer, Stage 1 VM & Integration
**Section:** `09 · TEAM CONTRIBUTIONS · 1 OF 5` | **Owner / Slot:** Yousef Hany (Verified Member Slide) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Maintained the GitHub repository (17 commits), built Stage 1 VM configurations and captures, packaged lab-booking-1.0.tar, and handled shared integration merges onto main.*

#### 1. What This Slide Means
This is Yousef Hany's dedicated contribution slide summarizing his verified Git commits, Stage 1 VM implementation files, image export, and shared cross-stage repository integration.

#### 2. What to Say (~30–60 Seconds)
> "My name is Yousef Hany, and I served as the repository maintainer, Stage 1 VM engineer, and cross-stage integrator. I initialized the GitHub repository, set up the project structure, and built the Stage 1 Virtual Machine configuration—including the systemd service unit, Nginx reverse proxy config, setup guide, and VM execution captures shown here. I also updated the application templates and database schema, fixed Windows shell line endings with .gitattributes, exported the lab-booking-1.0.tar image, and integrated teammates' Stage 2, Stage 3, and Stage 4 packages onto the main branch across 17 verified commits."

#### 3. Important Technical Details
- Verified Git authorship: 17 commits across all branches (16 on main from 979518b to bb9ec6b + b3bfb61 on origin/stage3-k8s) plus PR #2.
- Direct Stage 1 artifacts: vm/app.service, vm/nginx-app.conf, docs/vm-setup.md, EV-S1-01 (student name 'yousef hany'), EV-S1-02, EV-S1-03.
- Shared Integration transparency: Commits 6b8b574 (Stage 2), b3bfb61 (Stage 3), and bb9ec6b (Stages 3–4 integration) merged teammates' packages onto main and are honestly labeled Shared Contribution / Integration.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *How did you configure systemd to restart the Flask app automatically on the VM?* | In vm/app.service, we configured ExecStart to run Gunicorn with 2 workers inside the virtual environment and set Restart=always, which EV-S1-03 proved works after pkill. |
| *Why did you add a .gitattributes file in commit dcdbd40?* | Windows converted shell scripts like run-stage2.sh to CRLF line endings, causing bash errors; adding .gitattributes forced LF line endings cleanly. |

#### 6. Transition
→ Next, Abdullah will present his work on Stage 2 Docker containerization.

---

### Slide 11 — Abdullah — Stage 2 Docker Container Engineer
**Section:** `09 · TEAM CONTRIBUTIONS · 2 OF 5` | **Owner / Slot:** Abdullah (Verified Member Slide) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Containerized the Flask app and PostgreSQL on bridge network labnet with named volume pgdata and prepared the Stage 2-to-3 image handoff.*

#### 1. What This Slide Means
This is Abdullah's dedicated contribution slide covering his verified Stage 2 Docker package commit, container architecture, setup guide, and booking capture.

#### 2. What to Say (~30–60 Seconds)
> "My name is Abdullah, and I was responsible for Stage 2: Docker containerization. I packaged the Stage 2 Docker configuration—including the Dockerfile built on python:3.12-slim with a non-root user, the automated run-stage2.sh script, .dockerignore, and the full Stage 2 setup guide—and uploaded it in commit 7f4196f. I configured the two-container architecture connecting web and postgres:16 over bridge network labnet with named volume pgdata for persistent storage, and documented the docker save handoff to Kubernetes. Main-branch unpacking and integration in commit 6b8b574 was completed as a shared contribution."

#### 3. Important Technical Details
- Verified identity & authorship: Named 'Container engineer: Abdullah' in docs/docker-setup.md line 1; Git author abdallah240100184 on commit 7f4196f (2026-12-07, files (1).zip / Stage2_Docker_Package.zip); student name 'abdallah' in EV-S2-03.
- Technical stack: Docker, Dockerfile (python:3.12-slim, non-root labuser), Bash (docker/run-stage2.sh), PostgreSQL 16, bridge network labnet, named volume pgdata.
- Shared Contribution note: Commit 6b8b574 (yousef) unpacked the Stage 2 package onto main, and EV-S2-02 shows prompt youse@yousef.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why did you include a .dockerignore file in Stage 2?* | To keep Git history, local environment secrets, virtual environments, and VM files out of the Docker build context so the image stays small and secure. |
| *How does the web container find the database container without hardcoding an IP address?* | Both containers join custom bridge network labnet, where Docker's built-in DNS resolves container name 'db' automatically when DB_HOST=db is passed. |

#### 6. Transition
→ Next, we move to Stage 3 Kubernetes orchestration and Amina / Omnia's documented role.

---

### Slide 12 — Amina / Omnia — Stage 3 Kubernetes Owner (Documented)
**Section:** `09 · TEAM CONTRIBUTIONS · 3 OF 5` | **Owner / Slot:** Amina / Omnia (Documented Stage 3 Owner) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Designated Stage 3 Kubernetes owner in docs/k8s-setup.md covering Deployment, Service, ConfigMap, and Secret design; Git authorship is not independently verified and integration was shared via yousef.*

#### 1. What This Slide Means
This slide presents the Stage 3 Kubernetes role documented for Amina / Omnia in the repository setup guides while transparently flagging that Git commits were pushed via yousef rather than an independent Git account.

#### 2. What to Say (~30–60 Seconds)
> "My responsibility in the project documentation is Stage 3: Kubernetes deployment on Minikube. The Stage 3 setup defines four core Kubernetes resources: a 2-replica lab-booking Deployment with a /health readiness probe, a NodePort Service on port 30080, a ConfigMap pointing DB_HOST to the Stage 2 database over labnet, and an imperative db-secret for passwords. It also documents the port-forward workaround for Minikube's dual-network limitation and verifies automatic Pod self-healing and one-command scaling from 2 to 4 replicas in EV-S3-01. To stay completely transparent, the Stage 3 files were committed through Yousef's Git account as shared integration, so individual Git authorship and final name spelling are noted openly."

#### 3. Important Technical Details
- Documented references: docs/k8s-setup.md line 3 ('Owner: Amina'), docs/docker-setup.md line 140 ('omnia') and line 148 ('Amina').
- Stage 3 artifacts: k8s/stage3/deployment.yaml, k8s/stage3/service.yaml, k8s/stage3/configmap.yaml, docs/k8s-setup.md, and EV-S3-01.
- Mandatory Accuracy Disclosure: Contribution Not Independently Verified in Git Authorship — commits b3bfb61 (origin/stage3-k8s) and bb9ec6b (main) were pushed under yousef, and EV-S3-01 displays prompt youse@yousef.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why did Stage 3 use kubectl port-forward instead of minikube service --url?* | Because connecting Minikube to the Stage 2 labnet Docker network gave the Minikube container three network addresses instead of two, which triggers a known error in minikube service --url. |
| *Why does this slide note 'Contribution Not Independently Verified in Git Authorship'?* | Our evidence standard never assigns Git commits without verified authorship; because Stage 3 commits were pushed under Yousef's account while docs/k8s-setup.md names Amina as owner, we state both facts transparently. |

#### 6. Transition
→ Next, Mahmoud Mohamed will present his verified implementation of Stage 4 Hybrid deployment.

---

### Slide 13 — Mahmoud Mohamed — Stage 4 Hybrid Engineer & Reviewer
**Section:** `09 · TEAM CONTRIBUTIONS · 4 OF 5` | **Owner / Slot:** Mahmoud Mohamed (Verified Member Slide) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Authored the complete Stage 4 Hybrid deployment in commit f797635 (9 files, +359/-30), including the manifest, architecture diagram, setup guide, v1.5 UI updates, and all 5 Stage 4 screenshots.*

#### 1. What This Slide Means
This is Mahmoud Mohamed's dedicated contribution slide grounded directly in his verified Git commit f797635 on branch origin/stage4-hybrid and his five execution captures.

#### 2. What to Say (~30–60 Seconds)
> "My name is Mahmoud Mohamed, and I built Stage 4: the Hybrid deployment model, and served as repository pull-request reviewer. In commit f797635 on branch stage4-hybrid, I created the hybrid Kubernetes manifest combining ConfigMap, Deployment, and Service so Minikube Pods connect directly to PostgreSQL on an external Ubuntu VM at port 5432. I wrote hybrid/explanation.md explaining why stateless compute belongs in Kubernetes while stateful data stays on a dedicated VM, drew the Draw.io hybrid architecture diagram, updated the v1.5 web interface, and captured all five Stage 4 screenshots verifying running Pods, live bookings, Pod replacement, and one-command scaling."

#### 3. Important Technical Details
- Verified Git authorship: Commit f797635 (Mahmoud Mohamed <mahmoud.mohamed100020@gmail.com>, 2026-12-19, branch origin/stage4-hybrid, 9 files, +359/-30 lines); later integrated onto main in bb9ec6b (Shared Integration).
- Additional references: Named Stage 4 owner in docs/k8s-setup.md L51 and PR reviewer in docs/docker-setup.md L189; host path C:\Users\mahmo\... and bookings by 'mahmoud' visible in EV-S4-02 through EV-S4-06.
- Tools & technologies: Kubernetes / Minikube, kubectl, Ubuntu VM, PostgreSQL (postgresql.conf / pg_hba.conf), Draw.io, PowerShell, Git.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *What two PostgreSQL files on the VM had to be changed so Kubernetes Pods could connect?* | postgresql.conf (setting listen_addresses = '*') so PostgreSQL listens beyond localhost, and pg_hba.conf adding a scram-sha-256 host rule for appdb and appuser. |
| *Why did you leave DB_HOST as <your_vm_ip> or a lab IP in the manifest rather than putting the database password in YAML?* | DB_HOST is a non-sensitive network address stored in ConfigMap lab-config, while DB_PASSWORD stays protected in an imperative Kubernetes Secret (db-secret). |

#### 6. Transition
→ Finally, Hadi Nossair will present his documentation, evidence audit, measurement framework, and presentation deliverables.

---

### Slide 14 — Hadi Nossair — Documentation, Measurements & Demonstration
**Section:** `09 · TEAM CONTRIBUTIONS · 5 OF 5` | **Owner / Slot:** Hadi Nossair (Verified Member Slide) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Audited all repository evidence and archives, authored the independent Table 7 and measurement suite, and produced the final report, 12 editorial visuals, 17-slide deck, Team Speaker Guide, and complete submission package.*

#### 1. What This Slide Means
This is Hadi Nossair's dedicated contribution slide showing his strictly isolated documentation, evidence-auditing, measurement-coordination, and demonstration deliverables on branch docs/hadi-visual-assets.

#### 2. What to Say (~30–60 Seconds)
> "My name is Hadi Nossair, and I was responsible strictly for documentation, measurement coordination, and demonstration materials. I audited every file, branch commit, screenshot, and the lab-booking-1.0.tar archive—without touching any teammate's implementation files—to build our Evidence Index and 18-entry Problems and Resolutions log with all exposed credentials safely redacted. I designed the standardized 3-trial, 3-layer measurement methodology and independent Table 7 so invalid captures and missing metrics are clearly separated from verified results. Finally, I authored the 8-page technical report PDF, 12 conceptual editorial visuals, this 17-slide presentation with speaker notes, the live demo script, the 3-minute backup video script, our printable Team Speaker Guide PDF, and the organized submission package."

#### 3. Important Technical Details
- Verified reference & branch: Named report/measurement coordinator in docs/docker-setup.md L175; authored all isolated deliverables on working branch docs/hadi-visual-assets (0 protected or teammate files modified).
- Key deliverables: LABBOOK_Final_Report.pdf (8 A4 pages), LABBOOK_Final_Presentation.pptx (17 slides + notes), LABBOOK_Team_Speaker_Guide.pdf, independent Table 7 (MD/CSV/notes), EVIDENCE_INDEX.md, problems-and-resolutions.md, 12 conceptual PNGs (AST-01–AST-12), demo-script.md, backup-video.md.
- Integrity standard: Separated conceptual visuals from execution captures, excluded invalid 0.37 s startup and Pod AGE recovery figures, and disclosed AI tooling transparently.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Why did you create an independent Table 7 under docs/measurements/ instead of editing docs/measurements.md?* | To strictly respect file ownership boundaries: docs/measurements.md is a shared/protected repo file, so creating an independent audited deliverable preserves original team history while giving examiners complete, honest metrics. |
| *Why didn't you generate a backup .mp4 video file on your machine?* | Because Docker Desktop's engine is stopped and Minikube and VMs are not installed on this documentation workstation, and we never fabricate synthetic terminal recordings. Instead, we prepared a ready-to-record 3-minute shot list and script. |

#### 6. Transition
→ Now let us review the real engineering challenges our team hit across all four stages and how they were resolved.

---

### Slide 15 — Challenges Encountered & Engineering Solutions
**Section:** `10 · CHALLENGES & SOLUTIONS` | **Owner / Slot:** Presenter Slot (Challenges & Security) | **Est. Time:** `0:45`  
**Visible Slide Takeaway:** *Every real deployment error—from port 80 conflicts and Windows CRLF bugs to Minikube networking and security advisories—is tracked honestly with verified resolution status.*

#### 1. What This Slide Means
This slide highlights the most important real-world bugs encountered during Stages 1–4, clearly separating confirmed resolutions from open advisories without disclosing any passwords.

#### 2. What to Say (~30–60 Seconds)
> "Real cloud deployments rarely work on the first try, and documenting what broke is one of the most valuable parts of engineering. In Stage 1, Apache2 blocked port 80, a glibc update broke PostgreSQL collations, and a template username caused systemd error 203/EXEC—all resolved cleanly. In Stage 2, Windows CRLF line endings broke our bash script until .gitattributes enforced LF in commit dcdbd40. In Stage 3, attaching Minikube to labnet broke minikube service --url, which we solved using kubectl port-forward, while pinning Kubernetes v1.31.0 resolved apiserver startup failures. Finally, our audit caught two security advisories—plaintext secret lines in docs/vm-setup.md and broad 0.0.0.0/0 Hybrid PostgreSQL access—which we logged for remediation without disclosing any sensitive values."

#### 3. Important Technical Details
- Full 18-entry engineering issue log lives in docs/evidence/problems-and-resolutions.md (distinguishing Verified Observation, Reported Issue, Suspected Cause, Confirmed Resolution, and Open Item).
- Key verified fixes: Apache removal + collation refresh + kali user path (EV-S1-03); .gitattributes LF enforcement (dcdbd40); kubectl port-forward 8081:5000 (EV-S3-01) & Minikube v1.31.0.
- Security hygiene (PRB-SEC-01 & PRB-SEC-02): Zero passwords, hashes, or secret keys are reproduced anywhere in slides, report, or documentation.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *How did you fix the Windows CRLF issue permanently so teammates wouldn't hit it again?* | By committing a .gitattributes file in commit dcdbd40 forcing LF line endings on shell scripts across all Git checkouts. |
| *What did you do when you found exposed credentials inside docs/vm-setup.md?* | Because docs/vm-setup.md is a teammate-owned protected file, we did not alter it silently; we logged security advisory PRB-SEC-01 recommending credential rotation while ensuring zero secret values appear in any submission deliverable. |

#### 6. Transition
→ Looking back at those four stages and challenges, let us summarize the key engineering lessons we learned.

---

### Slide 16 — Key Engineering Lessons Learned
**Section:** `11 · LESSONS LEARNED` | **Owner / Slot:** Presenter Slot (Lessons Learned) | **Est. Time:** `0:40`  
**Visible Slide Takeaway:** *Configuration separation, database-level constraints, standardized 3-layer metrics, and early secret hygiene are just as critical as writing application code.*

#### 1. What This Slide Means
This slide turns our hands-on experience across VM, Docker, Kubernetes, and Hybrid into four practical cloud engineering takeaways.

#### 2. What to Say (~30–60 Seconds)
> "Four clear engineering lessons stood out from building LabBook four ways. First, separate configuration from code: keeping DB_HOST and secrets outside the Python code let one container image move from Docker to Kubernetes to Hybrid without rebuilding. Second, enforce data integrity in the database: putting the partial unique index in PostgreSQL kept bookings safe regardless of how many Gunicorn workers or Kubernetes Pods were running. Third, define measurement boundaries before testing: separating App, Database, and Platform layers—and refusing to confuse Pod AGE with timed recovery—prevents misleading benchmarks. Fourth, automate repository and security hygiene early: keeping main's app/app.py synced with container images and running git grep checks before committing prevents drift and secret leaks."

#### 3. Important Technical Details
- Lesson 1 — Config Portability: Environment variables + ConfigMap + Secret decouple code from hosting infrastructure.
- Lesson 2 — Stateless vs. Stateful Split: Scale stateless web Pods freely in Kubernetes, while protecting stateful data on dedicated volumes or an external VM.
- Lesson 3 — Scientific Benchmarking: Three identical trials, exact event boundaries (/health == 'ok' vs Pod Ready), and honest reporting of unavailable data.
- Visual note: Both 10-self-healing.png and 11-scalability.png on this slide are labeled [Conceptual Illustration] to frame these lessons visually.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *If you started this project again on Day 1, what is the first process change you would make?* | Agree on one final app version (v2) before capturing any stage screenshots, and run a shared benchmark script on one test machine so every stage fills all 24 Table 7 cells comparably. |
| *Why is distinguishing stateless from stateful components so important in cloud design?* | Stateless web containers can be deleted, replaced, or scaled in seconds without losing user data, whereas stateful databases need persistent storage, backups, and careful network rules. |

#### 6. Transition
→ To wrap up, let us summarize what we proved and outline clear next steps for future improvements.

---

### Slide 17 — Conclusion & Future Improvements
**Section:** `12 · CONCLUSION & FUTURE WORK` | **Owner / Slot:** Closing Presenter (Neutral Slot) | **Est. Time:** `0:35`  
**Visible Slide Takeaway:** *LabBook proved portable container packaging, conflict-free database booking, and 1-command Kubernetes scaling—with four clear technical steps ready for future completion.*

#### 1. What This Slide Means
This closing slide summarizes the proven achievements of the project, states four concrete engineering next steps, and opens the floor for live demonstration or examiner Q&A.

#### 2. What to Say (~30–60 Seconds)
> "To conclude, LabBook: One Service, Four Ways proved three core cloud engineering outcomes using verified evidence: portable container packaging that moves across Docker, Kubernetes, and Hybrid through configuration alone; atomic database conflict protection via PostgreSQL's partial unique index; and effortless 1-command horizontal scaling with automated Pod self-healing in Kubernetes and Hybrid. For future improvements, four clear steps stand ready: run the 9 missing live benchmarks on one standardized host to complete Table 7; sync v2 app/app.py on main and rotate exposed Stage 1 credentials; tighten Hybrid pg_hba.conf from 0.0.0.0/0 to the exact cluster subnet; and record the 3-minute backup video using our finished script. Thank you for listening—we are ready for your questions and demonstration."

#### 3. Important Technical Details
- Supporting submission package: 8-page technical report (LABBOOK_Final_Report.pdf), 17-slide deck with speaker notes (LABBOOK_Final_Presentation.pptx), Team Speaker Guide (LABBOOK_Team_Speaker_Guide.pdf), independent Table 7, live demo script (demo-script.md), and 3-minute backup video plan (backup-video.md).
- Four concrete future engineering improvements: (1) Execute the 9 missing live Table 7 measurements on one consistent host; (2) Unify v2 app/app.py on main and rotate redacted Stage 1 credentials; (3) Restrict Hybrid PostgreSQL pg_hba.conf CIDR; (4) Add CI/CD checks and record the live 3-minute backup video.

#### 4. What the Examiner May Ask & 5. Simple Answers

| Likely Examiner Question | Simple, Verified Answer |
|---|---|
| *Which deployment model would you recommend for a real university lab with 500 students?* | Stage 4 (Hybrid) or a managed-database Kubernetes setup: stateless Flask Pods scale easily during peak registration hours while PostgreSQL stays safely isolated with automated backups on a dedicated server or managed DB service. |
| *Where can the examiner check all raw evidence IDs and missing-data notes?* | In docs/evidence/EVIDENCE_INDEX.md, docs/measurements/table-7-evidence-notes.md, and our 8-page report deliverables/LABBOOK_Final_Report.pdf. |

#### 6. Transition
→ End of slides — hand off cleanly to live demonstration (docs/demo/demo-script.md) or examiner Q&A.

---

## 4. Plain-English Technical Glossary

| Term | Simple Explanation |
|---|---|
| **Virtual Machine (VM)** | A full simulated computer running its own guest operating system (Kali or Ubuntu Linux) on top of host hardware using a hypervisor like VMware. |
| **Nginx Reverse Proxy** | A web server listening on standard port 80 that receives browser requests and forwards them safely to Gunicorn on internal port 5000. |
| **Gunicorn (WSGI Server)** | A production Python web server that runs multiple worker processes (-w 2) so Flask can handle several student requests at once. |
| **systemd (Restart=always)** | Linux's background service manager. Setting Restart=always tells Linux to restart Gunicorn automatically if the process crashes or is killed. |
| **Docker Image vs. Container** | An image (lab-booking:1.0) is a read-only template built from a Dockerfile. A container (web) is a live running copy created from that image. |
| **Docker Bridge Network (labnet)** | A private virtual network inside Docker that lets containers talk by container name (DB_HOST=db) without exposing the database publicly. |
| **Named Volume (pgdata)** | Persistent storage managed by Docker outside the container so PostgreSQL bookings survive even when the db container is removed and recreated. |
| **OCI Archive (lab-booking-1.0.tar)** | An exported standalone file created by docker save (50.09 MB compressed / 142.80 MB uncompressed) used to load lab-booking:1.0 offline into Minikube. |
| **Kubernetes Pod** | The smallest runnable unit in Kubernetes, wrapping one or more containers (our Flask app) with a shared network identity. |
| **Deployment & ReplicaSet** | A Deployment declares the desired number of app copies (e.g., 2 or 4); its ReplicaSet automatically creates a replacement Pod if one is deleted. |
| **Service (NodePort 30080)** | A stable network endpoint (lab-booking-svc) that automatically load-balances incoming traffic across all healthy Pods matching app: lab-booking. |
| **ConfigMap vs. Secret** | ConfigMap (lab-config) stores non-sensitive settings like DB_HOST, while Secret (db-secret) stores sensitive credentials like DB_PASSWORD outside Git YAML. |
| **Readiness Probe (/health)** | A periodic Kubernetes HTTP check on GET /health:5000 that ensures user traffic is only sent to Pods ready to answer requests. |
| **kubectl port-forward** | A safe local tunnel mapping localhost:8081 on the host directly to lab-booking-svc port 5000 inside Minikube. |
| **Partial Unique Index** | PostgreSQL rule (one_booking_per_slot) preventing two confirmed bookings for the same resource, date, and slot while letting cancelled slots be rebooked. |
| **Stateless vs. Stateful** | Stateless apps (Flask) keep no permanent data inside themselves and scale easily; stateful databases (PostgreSQL) store permanent records needing isolated storage. |
| **Hybrid Deployment** | Running stateless application Pods inside Kubernetes while connecting over the network to a stateful PostgreSQL database hosted on an external VM. |
| **Three-Layer Measurement** | Measuring Application, Database, and Platform/Host RAM and disk separately so OS or Minikube overhead is never miscounted as app usage. |

---

## 5. Final 60-Second Pre-Presentation Check

- [ ] Confirm who is speaking on neutral technical slides (`Slides 1–9` and `Slides 15–17`).
- [ ] Confirm final spelling of `Amina` vs. `Omnia` and confirm Slides 10–14 presenters.
- [ ] Open PowerPoint in **Presenter View** so the embedded 6-part speaker notes appear automatically on the laptop screen while the audience sees clean slides.
- [ ] Keep `docs/evidence/EVIDENCE_INDEX.md` and `docs/measurements/table-7-final.md` open in a backup tab in case an examiner asks for an exact Evidence ID.
