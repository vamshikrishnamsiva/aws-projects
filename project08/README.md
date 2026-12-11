# Containerized Flask App Deployment on Amazon ECR & ECS with Distroless Docker

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/Amazon_ECR-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="Amazon ECR" />
  <img src="https://img.shields.io/badge/Amazon_ECS-FF9900?style=for-the-badge&logo=amazonecs&logoColor=white" alt="Amazon ECS" />
  <img src="https://img.shields.io/badge/Docker-Distroless-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Python_Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/CloudWatch_Logs-FF4F8B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white" alt="CloudWatch" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Status" />
</p>

<p align="center">
  <a href="https://youtu.be/BC_tbwontvU">
    <img src="https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch Video on YouTube" />
  </a>
</p>

---

## 1. Objective & Architecture Overview

The objective of this project is to containerize a **Python Flask** microservice using a **multi-stage Distroless Docker build**, push the lightweight image (`21.31 MB`) to **Amazon Elastic Container Registry (ECR)**, deploy it on **Amazon Elastic Container Service (ECS)**, and monitor container startup and runtime output through **Amazon CloudWatch Logs**.

### Architecture Highlights
- **Flask REST API ([src/app.py](src/app.py)):** Exposes `/`, `/greet/<name>`, `/health`, `/info`, `/container`, `/time`, and a custom JSON `404` handler on port `3000`.
- **Multi-Stage Distroless Container ([src/Dockerfile](src/Dockerfile)):** Builds dependencies in `python:3.11-slim-bookworm` and copies only `/app/dependencies` and `app.py` into `gcr.io/distroless/python3-debian12:nonroot`, resulting in a minimal `21.31 MB` non-root image.
- **Private Container Registry (Amazon ECR):** Private repository `flask-app` (`us-east-1`) with AES-256 encryption storing the tagged `:latest` image.
- **Container Orchestration (Amazon ECS):** ECS cluster `flask-app-cluster` running task definitions (`flask-app-task` → `flask-app-taskv2`) with CloudWatch log streaming enabled (`/ecs/flask-app-task`).

---

## 2. AWS Services & Concepts Reference

<details>
<summary><strong>AWS Services & Concepts Details (Click to Expand)</strong></summary>

- **Amazon ECR (Elastic Container Registry):** Fully managed private Docker container registry used to store, version, and serve container images securely within AWS.
- **Amazon ECS (Elastic Container Service):** Fully managed container orchestration service that runs and scales containerized tasks using Task Definitions (`flask-app-task`, `flask-app-taskv2`).
- **Multi-Stage Distroless Docker Build:** Separates build-time tools (`pip`) from the minimal runtime image (`gcr.io/distroless/python3-debian12:nonroot`), reducing image size (`21.31 MB`) and minimizing attack surface by running as `nonroot` without a shell or package manager.
- **Amazon CloudWatch Logs:** Captures `stdout`/`stderr` streams from ECS containers (`/ecs/flask-app-task`), making it essential for debugging dependency errors and verifying live container startup.

</details>

---

## 3. End-to-End Implementation Steps

### Step 1: Create Private ECR Repository & Push Multi-Stage Docker Image

Created the private Amazon ECR repository `flask-app` in `us-east-1`, authenticated Docker with AWS ECR, built the multi-stage Distroless image from [src/Dockerfile](src/Dockerfile), and pushed `:latest` using the commands in [src/cmds.txt](src/cmds.txt).

| Parameter              | Value                                        |
| :--------------------- | :------------------------------------------- |
| **Repository Name**    | `flask-app`                                  |
| **Region**             | `us-east-1` (N. Virginia)                    |
| **Encryption**         | `AES-256`                                    |
| **Image Tag / Size**   | `latest` / `21.31 MB`                        |
| **Base Runtime Image** | `gcr.io/distroless/python3-debian12:nonroot` |

```bash
# Authenticate Docker to Amazon ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com

# Build and push the image
docker build -t <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/flask-app:latest .
docker push <AWS_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/flask-app:latest
```

<p align="center">
  <img src="public/01.png" alt="ECR Private Repository Created" /><br>
  <em>Figure 1.1: Amazon ECR private repository <code>flask-app</code> created in <code>us-east-1</code>.</em>
</p>

<p align="center">
  <img src="public/02.png" alt="ECR Pushed Docker Image" /><br>
  <em>Figure 1.2: Multi-stage Distroless image (<code>21.31 MB</code>) tagged as <code>latest</code> in ECR.</em>
</p>

---

### Step 2: Create ECS Cluster & Task Definition

Created the ECS cluster `flask-app-cluster` and registered the initial task definition `flask-app-task` pointing to the `flask-app:latest` ECR image on container port `3000` with CloudWatch logging enabled.

| Parameter           | Value                 |
| :------------------ | :-------------------- |
| **Cluster Name**    | `flask-app-cluster`   |
| **Task Definition** | `flask-app-task`      |
| **Container Port**  | `3000`                |
| **Log Group**       | `/ecs/flask-app-task` |

<p align="center">
  <img src="public/03.png" alt="ECS Cluster Created" /><br>
  <em>Figure 2.1: Amazon ECS cluster <code>flask-app-cluster</code> active and ready.</em>
</p>

<p align="center">
  <img src="public/04.png" alt="ECS Task Definition Created" /><br>
  <em>Figure 2.2: Task definition <code>flask-app-task</code> active in Amazon ECS.</em>
</p>

---

### Step 3: Run ECS Task & Inspect CloudWatch Logs

Launched a task in `flask-app-cluster` using `flask-app-task:1` and monitored container startup in CloudWatch Logs (`/ecs/flask-app-task`).

<p align="center">
  <img src="public/05.png" alt="ECS Task Provisioning" /><br>
  <em>Figure 3.1: ECS task <code>4a62fadb...</code> provisioning from <code>flask-app-task:1</code>.</em>
</p>

---

## 4. Troubleshooting & Issues Faced (Lessons Learned)

### Issue 1: Flask / Werkzeug `ImportError` & Missing Production Dependencies
- **Symptoms:** The initial ECS task failed to stay running. Inspecting **CloudWatch Logs** (`/ecs/flask-app-task`, stream `ecs/Main1/4a62fadb320b44b5ae0f5eb963b980dd`) revealed:
  ```text
  from werkzeug.urls import url_quote
  ImportError: cannot import name 'url_quote' from 'werkzeug.urls' (/app/dependencies/werkzeug/urls.py)
  ```
- **Root Cause:** `requirements.txt` initially lacked pinned compatible versions (`Flask>=3.1,<4.0`) and `gunicorn>=23.0,<24.0`, resulting in an incompatible `Flask` / `Werkzeug` dependency pair inside the container.
- **Fix:** Updated [src/requirements.txt](src/requirements.txt) to pin `Flask>=3.1,<4.0` and add `gunicorn>=23.0,<24.0`, then rebuilt the Docker image without cache (`docker build --no-cache`) and tested it locally before pushing to ECR.

<p align="center">
  <img src="public/06.png" alt="CloudWatch Logs Werkzeug ImportError" /><br>
  <em>Figure 4.1: CloudWatch Logs showing <code>ImportError: cannot import name 'url_quote' from 'werkzeug.urls'</code>.</em>
</p>

---

### Issue 2: ECS Task Using Old Image Instead of the Newer ECR Image
- **Symptoms:** After pushing the updated image to ECR and re-running, the ECS task continued using the older image referenced by the previous task definition.
- **Fix:**
  1. Created a new ECS Task Definition **`flask-app-taskv2`** and updated its container image URI to point directly to the newer image in ECR.
  2. Launched a fresh ECS task using `flask-app-taskv2`.
- **Verification in CloudWatch Logs:** Checking the new CloudWatch log stream (`ecs/Main11/9655...`) confirmed the Flask app started cleanly and is listening on `0.0.0.0:3000` (`http://172.31.34.30:3000`).

<p align="center">
  <img src="public/07.png" alt="New Task Definition flask-app-taskv2" /><br>
  <em>Figure 4.2: Updated task definition <code>flask-app-taskv2</code> created and active in ECS.</em>
</p>

<p align="center">
  <img src="public/08.png" alt="CloudWatch Logs Flask Running Successfully" /><br>
  <em>Figure 4.3: CloudWatch Logs confirming the Flask application is running on <code>0.0.0.0:3000</code> inside ECS.</em>
</p>

---

## 5. Video Tutorial & Walkthrough

> [!TIP]
> 📺 **Watch the complete step-by-step video walkthrough on YouTube:**
>
> [![Watch Video on YouTube](https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube)](https://youtu.be/BC_tbwontvU)
