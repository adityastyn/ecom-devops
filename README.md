<p align="center">
  <a href="https://adityastyn-portfolio.vercel.app/#/projects"><img src=".github/assets/banner.svg" alt="E-commerce DevOps" width="100%"></a>
</p>

<p align="center">
  <img src=".github/assets/stack.svg" alt="Terraform · Ansible · Kubernetes · Docker · GitHub Actions · Prometheus · Flask" height="36">
</p>

<p align="center">
  <b>E-commerce DevOps</b> — Containerised Flask catalogue service with Terraform, Ansible, Kubernetes manifests, GitHub Actions and Prometheus monitoring.
  <br><br>
  <a href="https://adityastyn-portfolio.vercel.app"><b>Portfolio</b></a> &nbsp;·&nbsp; <a href="https://github.com/adityastyn"><b>GitHub</b></a> &nbsp;·&nbsp; <a href="https://linkedin.com/in/aditya-satyanarayanan"><b>LinkedIn</b></a>
</p>

---

<!-- body -->
## Overview

A small Flask catalogue service (`/`, `/health`, Prometheus `/metrics`) used as the payload for a full infrastructure-as-code pipeline: provision with **Terraform**, configure with **Ansible**, ship with **GitHub Actions**, run on **Kubernetes** and watch with **Prometheus**.

## Repository layout

| Path | Purpose |
|---|---|
| `app.py` · `test_app.py` | Flask service with Prometheus metrics, and its tests |
| `Dockerfile` | Container image for the service |
| `terraform/` | Cloud infrastructure (`main.tf`) |
| `ansible/` | Host configuration and monitoring playbooks |
| `k8s/` | Deployment and Service manifests |
| `k8s-monitoring/` · `monitoring.yml` | ServiceMonitor and Prometheus config |
| `.github/workflows/deploy.yml` | CI/CD: test, build, deploy |

## Run locally

```bash
pip install -r requirements.txt
python -m pytest
python app.py            # http://localhost:5000  ·  /health  ·  /metrics
```

## Deploy

```bash
cd terraform && terraform init && terraform apply
ansible-playbook -i ansible/inventory.ini ansible/playbook.yml
kubectl apply -f k8s/ -f k8s-monitoring/
```
<!-- /body -->

---

<p align="center">
  <a href="https://adityastyn-portfolio.vercel.app"><img src=".github/assets/footer.svg" alt="Aditya Satyanarayanan · portfolio" width="100%"></a>
</p>
