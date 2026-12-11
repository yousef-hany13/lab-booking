# Stage 3: Kubernetes (minikube)

Owner: Amina. Names are fixed: Deployment lab-booking (2 replicas, label app: lab-booking), Service lab-booking-svc (NodePort 30080), ConfigMap lab-config (DB_HOST), Secret db-secret.

## Requirements
Docker Desktop running, minikube, kubectl, the file lab-booking-1.0.tar, the Stage 2 db container.

## 1. Start the cluster
    minikube start --driver=docker --kubernetes-version=v1.31.0 --cpus=2 --memory=3000
    kubectl get nodes

## 2. Load the image
    minikube image load lab-booking-1.0.tar
    minikube image ls | grep lab-booking

## 3. Database for Stage 3 (Stage 2 db container)
    docker start db
    docker network connect labnet minikube
    docker inspect -f '{{(index .NetworkSettings.Networks "labnet").IPAddress}}' db
Put this IP in DB_HOST in k8s/stage3/configmap.yaml.

## 4. Secret (command only, never a YAML)
    read -s -p "DB password: " DBP; echo
    read -s -p "Admin password: " ADMP; echo
    kubectl create secret generic db-secret \
      --from-literal=DB_PASSWORD="$DBP" \
      --from-literal=ADMIN_PASSWORD="$ADMP" \
      --from-literal=SECRET_KEY="$(openssl rand -hex 16)"
    unset DBP ADMP
DB_PASSWORD must match the password the database was created with.

## 5. Apply
    kubectl apply -f k8s/stage3/configmap.yaml
    kubectl apply -f k8s/stage3/deployment.yaml
    kubectl apply -f k8s/stage3/service.yaml
    kubectl get pods -w

## 6. Open the app
    kubectl port-forward svc/lab-booking-svc 8081:5000
Open http://localhost:8081 and check http://localhost:8081/health returns ok.

## 7. Verify
| Check | Command | Expected |
|---|---|---|
| Pods | kubectl get pods | 2 Running |
| Service | kubectl get svc | 5000:30080/TCP |
| Self-healing | kubectl delete pod NAME | a new pod appears |
| Scaling | kubectl scale deployment lab-booking --replicas=4 | 4 pods |
| DB reachable | kubectl run nettest --rm -it --image=busybox --restart=Never -- nc -zv DB_IP 5432 | open |

## For Stage 4 (Mahmoud)
Change DB_HOST to the VM IP, then restart:
    kubectl edit configmap lab-config
    kubectl rollout restart deployment lab-booking
If the database password differs on the VM, recreate the secret:
    kubectl delete secret db-secret
and run step 4 again, then restart the deployment.

## Problems encountered
| Problem | Cause | Fix |
|---|---|---|
| minikube service --url fails: "container addresses should have 2 values, got 3" | minikube was connected to a second Docker network (labnet) | use kubectl port-forward instead |
| apiserver never appeared (K8S_APISERVER_MISSING) | Kubernetes version too new or not enough resources | delete the profile, start with --kubernetes-version=v1.31.0 and 3 GB RAM |
| Pods stay in CreateContainerConfigError | Secret db-secret missing or wrong key | create it with the command in step 4 |
| Pages return 500 | DB_HOST wrong or password differs from the database | check the IP and the password |
| Database IP changes after restart | Docker assigns IPs dynamically | run the inspect command again, update the ConfigMap, restart the deployment |

## Checkpoint answers
- What replaced the deleted Pod? The Deployment (through its ReplicaSet) keeps 2 replicas and creates a new Pod.
- What does the Service do? It gives a stable address and load-balances across the Pods with the label app: lab-booking.
