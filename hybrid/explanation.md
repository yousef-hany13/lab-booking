# Stage 4: Hybrid Deployment

## 1. Overview
The Hybrid model combines all three previous stages without changing any application code:
- **Virtual Machine (Stage 1):** PostgreSQL (`appdb`) runs on the Ubuntu VM (`<your_vm_ip>:5432`).
- **Containers (Stage 2):** The Flask + Gunicorn web application uses the `lab-booking:1.0` container image built in Stage 2.
- **Kubernetes (Stage 3):** Minikube runs the application as a 2-replica `Deployment` (`lab-booking`) exposed by a `NodePort` `Service` (`lab-booking-svc`), connecting across the network to PostgreSQL on the VM.

---

## 2. Why Each Component Is Placed Where It Is
- **Why the database is on the Virtual Machine:**
  A database is **stateful**—bookings must persist even when application Pods crash, restart, scale down, or are deleted. Keeping PostgreSQL on the dedicated VM isolates stored data from Kubernetes Pod lifecycles and mirrors production cloud setups where databases run on dedicated VMs or managed DB hosts.
- **Why the application is in containers on Kubernetes:**
  The Flask web server (`app/app.py`) is **stateless**. Packaging it as a container (`lab-booking:1.0`) and running it in Kubernetes gives fast scaling (e.g., `2 -> 4` replicas), load balancing via `lab-booking-svc`, and automatic self-healing when a Pod is deleted.
- **How the application finds the database:**
  `lab-config` (in `hybrid/app-deployment-hybrid.yaml`) sets `DB_HOST: "<your_vm_ip>"` (replace `<your_vm_ip>` with your Ubuntu VM's IP from `hostname -I`), and `db-secret` (created with `kubectl create secret`) supplies `DB_PASSWORD`, `ADMIN_PASSWORD`, and `SECRET_KEY`. Each Pod receives these as environment variables and connects to `<your_vm_ip>:5432`.

---

## 3. How to Run Stage 4

### A. Allow external connections on the Ubuntu VM (PostgreSQL)
Inside the Ubuntu VM (check its IP with `hostname -I`):
```bash
sudo sed -i "s/^#\?listen_addresses\s*=.*/listen_addresses = '*'/" /etc/postgresql/*/main/postgresql.conf
echo "host    appdb    appuser    0.0.0.0/0    scram-sha-256" | sudo tee -a /etc/postgresql/*/main/pg_hba.conf
sudo systemctl restart postgresql
sudo ss -tlnp | grep 5432
```
If `ufw` is active on the VM:
```bash
sudo ufw allow 5432/tcp
```

### B. Start Minikube and load the Stage 2 image
On the Windows host (with Docker Desktop running):
```bash
minikube start --driver=docker --kubernetes-version=v1.31.0 --cpus=2 --memory=1800
minikube image load lab-booking:1.0
```

### C. Create the Secret (never store real passwords in YAML)
Use the same password configured for `appuser` on the VM PostgreSQL:
```bash
read -r -s -p "VM DB password: " DBP; echo
read -r -s -p "Admin password: " ADMP; echo
kubectl create secret generic db-secret \
  --from-literal=DB_PASSWORD="$DBP" \
  --from-literal=ADMIN_PASSWORD="$ADMP" \
  --from-literal=SECRET_KEY="$(openssl rand -hex 16)"
unset DBP ADMP
```

### D. Deploy the Hybrid manifest and open the app
Replace `<your_vm_ip>` in `hybrid/app-deployment-hybrid.yaml` with your VM's IP address (from `hostname -I` inside the VM), then apply:
```bash
kubectl apply -f hybrid/app-deployment-hybrid.yaml
kubectl get pods,svc
kubectl port-forward svc/lab-booking-svc 8081:5000
```
Open `http://localhost:8081` (and verify `http://localhost:8081/health` returns `ok`).

---

## 4. Verification (Persistence, Self-Healing, and Scaling)
1. **Read/write to VM DB:** Reserve a slot at `http://localhost:8081`, then check inside the VM:
   ```bash
   psql -h localhost -U appuser -d appdb -c "SELECT * FROM bookings;"
   ```
2. **Self-healing + data survival:**
   ```bash
   kubectl delete pod <POD_NAME>
   kubectl get pods
   ```
   A new Pod starts automatically and `http://localhost:8081/bookings` still shows all bookings stored on the VM.
3. **Scaling (2 to 4 replicas):**
   ```bash
   kubectl scale deployment lab-booking --replicas=4
   kubectl get pods
   ```

---

## 5. Screenshots Checklist (`hybrid/screenshots/`)
Save evidence screenshots in `hybrid/screenshots/`:
- `pods-running.png`: `kubectl get pods,svc` and `kubectl get configmap lab-config -o yaml` showing 2 running Pods pointing to the VM IP.
- `hybrid-booking.png`: Browser showing the booking form on `http://localhost:8081`.
- `hybrid-bookings-list.png`: Browser showing `http://localhost:8081/bookings` reading bookings stored in the VM PostgreSQL.
- `self-healing-persistence.png`: Terminal showing `kubectl delete pod ...` + replacement Pod + bookings still intact afterward.
- `scaling-4-replicas.png`: `kubectl scale deployment lab-booking --replicas=4` and `kubectl get pods` showing 4 running Pods.
