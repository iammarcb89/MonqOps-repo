# MonqOps‑repo
### A Production‑Style DevOps Practice Lab Featuring a Systemd‑Managed Python Web Service

![CI](https://github.com/iammarcb89/MonqOps-repo/actions/workflows/ci.yml/badge.svg)

---

## 📌 Overview

**MonqOps‑repo** is a structured DevOps laboratory project built to simulate real‑world service deployment workflows.  
It features a Python-based HTTP service deployed as a **systemd‑managed background service**, complete with health checking, readiness, version metadata, host info, and basic metrics for observability.  

This repository demonstrates core DevOps and SRE concepts, including:  

- Linux system administration  
- Process lifecycle management with systemd  
- Observability & endpoint design  
- Automated deployments (scripts → later Ansible/Terraform/K8s)  
- Logging & monitoring patterns  
- CI-based linting and code quality checks  
- Infrastructure-as-Code ready structure  
- Python virtual environment workflow  

This project is intentionally built to mirror the early stages of production service development.

---

## 🚀 Features

### 🖥️ Python Web Service  
- Uses Python's standard library HTTP server  
- Runs under systemd with proper WorkingDirectory & ExecStart configs  
- Graceful shutdown via SIGTERM/SIGINT trapping  
- Structured JSON responses  
- Quiet and timestamped access logging  

### 📡 Observability & Health Endpoints  
| Endpoint | Purpose |
|---------|----------|
| `/healthz` | Basic liveness confirmation |
| `/readyz` | Readiness signal (suitable for load balancers) |
| `/version` | Application version metadata |
| `/info` | Hostname, time, and service info |
| `/metrics` | Requests counter, uptime, and host metadata |

### ⚙️ Systemd Integration  
- Custom unit file (`webapp.service`)  
- Environment overrides (via `/etc/default/webapp`)  
- Automatic restart policy  
- Logging via journald  
- Deployment through `install_systemd.sh`  

### 🔁 Deployment Automation Scripts  
Located in `scripts/`:

| Script | Function |
|--------|----------|
| `install_systemd.sh` | Deploy app → sync files → reload systemd → restart service |
| `dev_run.sh` | Run service locally without systemd |
| `uninstall_systemd.sh` | Clean removal of all systemd resources |

---

## 🧪 Development Workflow

### 1. Clone the Repository
```bash
git clone git@github.com:iammarcb89/MonqOps-repo.git
cd MonqOps-repo

### 2. Create and Activate a Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r dev-requirements.txt

### 3. Run Code Checks
```bash
python -m pyflakes app.py
black app.py

### 4. Run the App Locally (without systemd)
./scripts/dev_run.sh
curl -s http://localhost:8080/healthz

## 🔧 Systemd Deployment (Ubuntu) 

### 1. Deploy the Application
./scripts/install_systemd.sh

### 2. Check Status
systemctl status webapp --no-pager
journalctl -u webapp -f

### 3. Query Endpoints
curl -s http://localhost:8080/healthz
curl -s http://localhost:8080/readyz
curl -s http://localhost:8080/version
curl -s http://localhost:8080/info    | jq .
curl -s http://localhost:8080/metrics | jq .

## 📂 Repository Structure

MonqOps-repo/
├── app.py
├── README.md
├── requirements.txt
├── dev-requirements.txt
├── Makefile
├── diagram.mmd
│
├── scripts/
│   ├── install_systemd.sh
│   ├── dev_run.sh
│   └── uninstall_systemd.sh
│
├── systemd/
│   ├── webapp.service
│   └── webapp.env
│
└── .github/
    └── workflows/
        └── ci.yml

## 🏗️ Architecture Diagram

flowchart LR
    Dev[Developer Machine] -->|git push| GitHubRepo["(GitHub Repository)"]
    GitHubRepo --> CI[GitHub Actions CI]
    CI --> RepoStatus[Lint + Format Checks]

    Dev -->|SSH/SCP| Server["(Ubuntu Host)"]
    Server -->|systemctl start| Service[webapp.service]

    Service -->|binds| Port8080["(0.0.0.0:8080)"]
    Client[curl or browser] --> Port8080

    Service -->|logs| Journald["(journald)"]

## 🧭 Roadmap

✔ Stage 1 — Local Service Deployment (Completed)

Python HTTP service
Systemd automation
CI linting
Metrics and info endpoints

▶ Stage 2 — Multi‑VM Deployment (Next)

Deploy to additional Ubuntu VMs (KVM/VirtualBox)

▶ Stage 3 — Ansible Automation

Automatic deployment of systemd config & app files

▶ Stage 4 — Terraform IaC

VM provisioning via libvirt or cloud provider

▶ Stage 5 — Docker & Docker Compose

Container image + runtime configuration

▶ Stage 6 — Kubernetes Deployment

Deploy using Deployments, Services, and probes


🎯 Skills Demonstrated

Linux administration
Systemd service engineering
HTTP observability patterns
Automated deployments
CI/CD principles
Infrastructure‑as‑Code readiness
Python linting & formatting
Git workflow discipline
DevOps environment structuring


📜 License
MIT License — see the LICENSE file for details.
