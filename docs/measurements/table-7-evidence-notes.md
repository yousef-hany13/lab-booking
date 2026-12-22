# LABBOOK — Table 7 Evidence Notes & Verification Trace

**Project:** LABBOOK — ONE SERVICE. FOUR WAYS. (CET322 Introduction to Cloud Computing)  
**Author:** Hadi Nossair (Documentation, Measurement Coordination, and Demonstration)  
**Purpose:** Provide exact source citations, calculations, invalid-method exclusions, and local workstation checks backing `docs/measurements/table-7-final.md` and `docs/measurements/table-7-final.csv`.

---

## 1. Exact Source Verification of Every Retained Number

| Value in Table 7 | Exact Source File & Evidence ID | Verification Detail |
|---|---|---|
| Stage 2 Startup **`1.69 s`** mean (`1.72`, `1.63`, `1.71 s`; range `0.09 s`) | `docs/stage2/Screenshot 2026-12-06 205210.png` (`EV-S2-01`) | Terminal executed 3 loops of `docker stop web` → `docker start web` → `until [ "$(curl -s http://localhost:8080/health)" = "ok" ]`. Raw values: `1.71893 s`, `1.6255 s`, `1.71437 s`. Mean = `(1.71893 + 1.6255 + 1.71437) / 3 = 1.68627 s → 1.69 s`. |
| Stage 1 App RAM **`57.5 MiB`** (`peak 57.7M`) | `docs/image-3.png` (`EV-S1-03`) | `sudo systemctl status app` shows `Memory: 57.5M (peak: 57.7M)`, `CPU: 519ms`, `Main PID: 5244 (gunicorn)`, `Tasks: 4`. |
| Stage 1 VM Total RAM **`1.3 GiB` / `7.7 GiB`** | `docs/image-2.png` (`EV-S1-02`) | `free -h` shows `Mem: 7.7Gi total, 1.3Gi used, 5.0Gi free, 1.7Gi buff/cache, 6.4Gi available; Swap: 2.0Gi total, 0B used`. |
| Stage 1 VM Root Disk **`23 GiB` / `38 GiB` (`65%`)** | `docs/image-2.png` (`EV-S1-02`) | `df -h` shows `/dev/sda1 Size 38G, Used 23G, Avail 13G, Use% 65%, Mounted on /`. |
| Stage 2 Images **`204 MB` + `667 MB` = `871 MB`** | `docs/stage2/Screenshot 2026-12-06 205210.png` (`EV-S2-01`) | `docker image ls` printed `lab-booking:1.0 204MB` and `postgres:16 667MB` on `2026-12-06` (v1 image build). |
| Exported `lab-booking-1.0.tar` **`50.09 MB`** compressed / **`142.80 MB`** uncompressed layers | `lab-booking-1.0.tar` (repository root, commit `c730c22`) | Direct OCI manifest/config inspection verified: created `2026-12-10T17:17:47Z`, `amd64 linux`, **`Python 3.12.16`**, user `labuser`, `CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]`, containing the v2 app (`13,244 B` `app/app.py`, 5 slots `08:00–18:00`, RBAC & JSON API). Compressed archive on disk: `50,085,376 B` (`50.09 MB`); sum of uncompressed layers: `142,796,288 B` (`142.80 MB` / `136.18 MiB`). |
| Stage 3 & Stage 4 Scaling **`1` command** | `docs/stage 3/Screenshot 2026-12-12 000156.png` (`EV-S3-01`) & `hybrid/screenshots/scaling-4-replicas.png` (`EV-S4-06`) | Both directly execute `kubectl scale deployment lab-booking --replicas=4`. `EV-S3-01` confirms all 4 Pods at `1/1 Running`; `EV-S4-06` shows 4 Pods created (`2/4 Ready` at `3s`). |

---

## 2. Invalid Measurements Explicitly Excluded

1. **Stage 1 Startup `0.37 s` (`docs/image-2.png`, `EV-S1-02`) — EXCLUDED:**
   - Executed `sudo systemctl stop app` followed by `time (sudo systemctl start app && until curl -s localhost:5000/health >/dev/null; do sleep 0.1; done)`.
   - Three methodological flaws prevent standardized comparison: (a) it ran `systemctl start` rather than `systemctl restart`, (b) `curl -s ... >/dev/null` exits `0` on any HTTP reply (including HTTP `500`) without checking that the response body equals `"ok"`, and (c) only 1 trial was run instead of 3.
2. **Stage 1 `systemd` Restart as Database Persistence (`docs/image-3.png`, `EV-S1-03`) — EXCLUDED:**
   - Proves process supervision (`Restart=always` restarting Gunicorn after `pkill`), not that database records survive a PostgreSQL restart or VM reboot.
3. **Kubernetes Pod `AGE` as Recovery Time (`EV-S3-01` `10s`, `EV-S4-05` `16s`) — EXCLUDED:**
   - `AGE` only shows how long the replacement Pod existed before `kubectl get pods` was typed. It does not measure the elapsed time from `kubectl delete pod` until the replacement Pod became ready and served `/health`.
4. **Minikube Memory Flags as Measured RAM (`docs/k8s-setup.md L9`, `hybrid/explanation.md L39`) — EXCLUDED:**
   - `--memory=3000` and `--memory=1800` are cluster allocation limits, not observed idle RAM usage.

---

## 3. Configuration-Verified Entries (Clearly Distinguished from Runtime Tests)

- **Stage 2 Stop Behavior:** `docker/run-stage2.sh L37–43`, `docker-compose.yml L17–33`, and commit `8f8a927:docs/measurements.md` (preserved on `origin/stage4-hybrid`) confirm no Docker restart policy is defined; stopped containers therefore stay exited unless restarted manually. A runtime screenshot (`docker stop web` + `docker ps -a`) was not captured.
- **Stage 2 Volume Configuration:** `docker-compose.yml L11` and `docker/run-stage2.sh L20` mount named volume `pgdata` at `/var/lib/postgresql/data`. A runtime screenshot proving records survive `docker rm -f db` was not captured.
- **Stage 1 & Stage 2 Four-Copy Scaling Effort:** Code and configuration analysis of `vm/app.service`, `vm/nginx-app.conf`, `docker/run-stage2.sh`, and `docker-compose.yml` confirms single-port wiring (`5000` on VM; `8080:5000` on Docker), requiring manual multi-service/proxy edits (`≥ 7` commands on VM; `4` port-mapped runs or `≥ 5` commands + proxy on Docker). Neither 4-copy procedure was runtime-executed.

---

## 4. Safe Local Environment Availability Check (Read-Only)

Read-only runtime checks were performed on this workstation (`D:\`) to determine whether any live Stage 1–4 tests could be safely executed:
- **Docker:** `docker.exe` is installed, but the Docker Desktop Linux engine is not running (`open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`).
- **Kubernetes / Minikube:** `minikube` is not installed, and `kubectl` has no active Kubernetes API server.
- **Virtual Machines:** Neither `VBoxManage` (VirtualBox) nor `vmrun` (VMware) is installed on this workstation.

Consequently, the 9 `NOT AVAILABLE` cells genuinely require live execution on machines hosting the VM, Docker Desktop, and Minikube environments.
