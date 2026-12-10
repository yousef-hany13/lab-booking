# Table 7: measurements (average of three runs, idle system)

| Measure | VM | Containers | Kubernetes | Hybrid |
|---|---|---|---|---|
| Time to start the service | | | | |
| Disk space used | | | | |
| Memory used when idle | | | | |
| Behaviour when the application is stopped | systemd `Restart=always` restarts it | stays stopped (no restart policy) | | |
| Effort to run four copies of the application | | | | |

Commands: VM in [vm-setup.md](vm-setup.md), containers in [docker-setup.md](docker-setup.md).
