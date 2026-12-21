# ZeroClickInfraDeploy — Automated Multi-AZ AWS VPC, ALB, Bastion & Private EC2 Infrastructure

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/VPC-Multi--AZ-blue?style=for-the-badge&logo=amazon-vpc&logoColor=white" alt="VPC" />
  <img src="https://img.shields.io/badge/ALB-Layer_7-orange?style=for-the-badge&logo=awselasticloadbalancing&logoColor=white" alt="ALB" />
  <img src="https://img.shields.io/badge/Amazon_EC2-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white" alt="EC2" />
  <img src="https://img.shields.io/badge/Apache_HTTP-D22128?style=for-the-badge&logo=apache&logoColor=white" alt="Apache HTTP" />
  <img src="https://img.shields.io/badge/Status-In_Progress-success?style=for-the-badge" alt="Status" />
</p>

<p align="center">
  <a href="https://github.com/vamshikrishnamsiva/zeroclickinfradeploy">
    <img src="https://img.shields.io/badge/GitHub-ZeroClickInfraDeploy-181717?style=for-the-badge&logo=github&logoColor=white" alt="Project 09 GitHub Repo" />
  </a>
</p>

<p align="center">
  <img src="./public/zeroclickinfra01.gif" alt="ZeroClickInfraDeploy AWS Multi-AZ Architecture Animation" />
</p>

> [!NOTE]
> **Full Source Code & Automation Repository:** [https://github.com/vamshikrishnamsiva/zeroclickinfradeploy](https://github.com/vamshikrishnamsiva/zeroclickinfradeploy)

---

## 1. Objective & Architecture Overview

**ZeroClickInfraDeploy** automates the provisioning of a secure, highly available, multi-AZ AWS infrastructure in `us-east-1` (`us-east-1a` and `us-east-1b`)—eliminating manual console clicks while enforcing production networking and security isolation.

### Architecture Highlights
- **Multi-AZ VPC & Subnets:** Custom VPC spanning `us-east-1a` and `us-east-1b` with dedicated Public and Private subnets.
- **Edge & Outbound Networking:**
  - **Internet Gateway (IGW):** Handles public ingress/egress for the Application Load Balancer, Bastion Host, and NAT Gateway.
  - **NAT Gateway:** Deployed in the `us-east-1b` public subnet to provide outbound-only internet connectivity for private application instances (`App1a` and `App1b`).
- **Bastion Host (`BastionHost`):** Deployed in the `us-east-1a` public subnet with restricted admin-only access (`OnlyAdmin`) to securely SSH into private application servers.
- **Private Application Tier (Target Group):** Two `t3.micro` EC2 instances running **Apache HTTP** inside private subnets across both Availability Zones:
  - `zcid-dev-use1-app1a` (`us-east-1a`, Private IP: `10.0.11.88`)
  - `zcid-dev-use1-app1b` (`us-east-1b`, Private IP: `10.0.12.172`)
- **Application Load Balancer (`zcid-dev-use1-alb`):** Distributes incoming user HTTP traffic across both private backend targets in the Target Group.

---

## 2. Infrastructure Components Reference

<details>
<summary><strong>ZeroClickInfraDeploy Components (Click to Expand)</strong></summary>

| Component                     | Availability Zone           | Subnet Tier | Purpose                                                                  |
| :---------------------------- | :-------------------------- | :---------- | :----------------------------------------------------------------------- |
| **Internet Gateway (IGW)**    | Region-wide (`us-east-1`)   | Edge        | Public internet connectivity for ALB, Bastion, and NAT Gateway           |
| **Application Load Balancer** | `us-east-1a` & `us-east-1b` | Public      | Routes user HTTP traffic (`zcid.....com`) to the Target Group            |
| **Bastion Host**              | `us-east-1a`                | Public      | Admin-only jump server (`OnlyAdmin`) for SSH access to private instances |
| **NAT Gateway**               | `us-east-1b`                | Public      | Provides outbound internet access for private subnet instances           |
| **App Server 1a (`zcid...`)** | `us-east-1a`                | Private     | `t3.micro` Apache HTTP server                                            |
| **App Server 1b (`zcid...`)** | `us-east-1b`                | Private     | `t3.micro` Apache HTTP server                                            |

</details>

---

## 3. Load Balancing & Multi-AZ Verification

Accessing the Application Load Balancer DNS endpoint (`http://zcid....com`) confirms that requests are dynamically balanced across both private Apache HTTP servers in `us-east-1a` and `us-east-1b`.

### Backend Target 1 — `zcid...` (`us-east-1a`)
- **Instance ID:** `i-0917...`
- **Instance Type:** `t3.micro`
- **Web Server:** Apache HTTP

<p align="center">
  <img src="public/lb_01.png" alt="ALB Routing to zcid.... in us-east-1a" /><br>
  <em>Figure 1.1: ALB serving request from backend instance <code>zcid....</code> in <code>us-east-1a</code>.</em>
</p>

---

### Backend Target 2 — `zcid-dev-use1-app1b` (`us-east-1b`)
- **Instance ID:** `i-052d...`
- **Instance Type:** `t3.micro`
- **Web Server:** Apache HTTP

<p align="center">
  <img src="public/lb_02.png" alt="ALB Routing to zcid.... in us-east-1b" /><br>
  <em>Figure 1.2: ALB serving request from backend instance <code>zcid...</code> in <code>us-east-1b</code>.</em>
</p>
