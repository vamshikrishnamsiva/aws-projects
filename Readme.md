# AWS Hands-On Projects

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/DevOps-Cloud_Architecture-blue?style=for-the-badge" alt="DevOps" />
  <img src="https://img.shields.io/badge/AWS_Projects-7/9_Completed-success?style=for-the-badge" alt="AWS Projects" />
</p>

A collection of hands-on AWS cloud infrastructure, serverless, monitoring, CI/CD, and FinOps automation projects.

---

## Project 01 — AWS Production VPC Setup & Highly Available Multi-Tier Architecture

Designed and deployed a secure, fault-tolerant multi-AZ VPC architecture (`us-east-1a` & `us-east-1b`) featuring public/private subnets, Internet Gateway, NAT Gateways, a Bastion Host, an Auto Scaling Group, and an Application Load Balancer.

<p align="center">
  <a href="./project01/README.md">
    <img src="./project01/public/infra.gif" alt="AWS Production Infrastructure Architecture" />
  </a>
</p>

- **Project Link:** [Project 01 Documentation](./project01/README.md)
- **Demo:** [Watch Here](https://youtu.be/JEoUEBt6pOc)

---

## Project 02 — AWS S3 Static Website Hosting

Hosted a fully serverless static website on Amazon S3 (`prod-portfolio-086`) by enabling Static Website Hosting, disabling Block Public Access, and attaching a public-read `s3:GetObject` bucket policy.

<p align="center">
  <a href="./project02/README.md">
    <img src="./project02/public/S3StorageClassess.png" alt="AWS S3 Static Website Hosting" />
  </a>
</p>

- **Project Link:** [Project 02 Documentation](./project02/README.md)
- **Demo:** [Watch Here](https://youtu.be/goPLtLPoaFs)

---

## Project 03 — AWS Infrastructure Cloudformation *(In Progress)*

<p>
  <img src="https://img.shields.io/badge/AWS_Projects-In_Progress-yellow?style=for-the-badge" alt="AWS Projects" />
</p>

> [!IMPORTANT]
> Currently working on this project — documentation and demo coming soon.

---

## Project 04 — AWS CI/CD Pipeline Automation *(In Progress)*

<p>
  <img src="https://img.shields.io/badge/AWS_Projects-In_Progress-yellow?style=for-the-badge" alt="AWS Projects" />
</p>

> [!IMPORTANT]
> Currently working on this project — documentation and demo coming soon.

- **GitHub Repository:** [aws-projects-cicd01](https://github.com/vamshikrishnamsiva/aws-projects-cicd01)

---

## Project 05 — AWS CloudWatch Alarm for EC2 CPU Utilization with SNS Email Notifications

Configured proactive server monitoring using an Amazon CloudWatch Metric Alarm (`CPUUtilization >= 45%`) connected to an Amazon SNS email topic, validated with a Python CPU load simulation script.

<p align="center">
  <a href="./project05/README.md">
    <img src="./project05/public/CloudWatch.gif" alt="AWS CloudWatch Alarm Animation" />
  </a>
</p>

- **Project Link:** [Project 05 Documentation](./project05/README.md)
- **Demo:** [Watch Here](https://youtu.be/I3rj_4BuBmk)

---

## Project 06 — AWS EBS Snapshot Cost Optimization using AWS Lambda & Boto3

Built a serverless AWS FinOps cleanup solution using AWS Lambda (`boto3`) and least-privilege IAM inline policies to automatically retain active snapshots and delete stale or orphaned EBS snapshots.

<p align="center">
  <a href="./project06/README.md">
    <img src="./project06/public/CloudWatch.gif" alt="AWS EBS Snapshot Cost Optimization Animation" />
  </a>
</p>

- **Project Link:** [Project 06 Documentation](./project06/README.md)
- **Demo:** [Watch Here](https://youtu.be/Kx_S4AqvnjA)

---

## Project 07 — Static Website Hosting on Amazon S3 with CloudFront & Origin Access Control (OAC)

Hosted a static website (`mycloudsite`) on a completely private Amazon S3 bucket (`mycloudsite-static-origin`, Block All Public Access enabled) and delivered it globally over HTTPS using Amazon CloudFront and Origin Access Control (OAC).

<p align="center">
  <a href="./project07/README.md">
    <img src="./project07/public/S3_cloudfront.gif" alt="Amazon S3 and CloudFront OAC Architecture Animation" />
  </a>
</p>

- **Project Link:** [Project 07 Documentation](./project07/README.md)
- **Demo:** [Watch Here](https://youtu.be/wcj3o_-5QVA)

---

## Project 08 — Containerized Flask App Deployment on Amazon ECR & ECS with Distroless Docker

Containerized a Python Flask REST API using a multi-stage Distroless Docker build (`21.31 MB`), pushed it to a private Amazon ECR repository (`flask-app`), deployed it on Amazon ECS (`flask-app-cluster`), and debugged runtime logs in Amazon CloudWatch Logs.

<p align="center">
  <a href="./project08/README.md">
    <img src="./project08/public/08.png" alt="Flask Container Running in Amazon ECS via CloudWatch Logs" />
  </a>
</p>

- **Project Link:** [Project 08 Documentation](./project08/README.md)
- **Demo:** [Watch Here](https://youtu.be/BC_tbwontvU)

---

## Project 09 — ZeroClickInfraDeploy (Automated Multi-AZ VPC, ALB, Bastion & Private EC2)

Automated provisioning of a secure multi-AZ AWS VPC infrastructure (`us-east-1a` & `us-east-1b`) featuring public/private subnets, Internet Gateway, NAT Gateway, an admin-only Bastion Host, and an Application Load Balancer routing traffic across private Apache HTTP servers.

<p align="center">
  <a href="./project09/README.md">
    <img src="./project09/public/zeroclickinfra01.gif" alt="ZeroClickInfraDeploy AWS Multi-AZ Architecture Animation" />
  </a>
</p>

- **Project Link:** [Project 09 Documentation](./project09/README.md)
- **GitHub Repository:** [zeroclickinfradeploy](https://github.com/vamshikrishnamsiva/zeroclickinfradeploy)
