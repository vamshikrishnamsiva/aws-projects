# AWS EBS Snapshot Cost Optimization using AWS Lambda & Boto3

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/AWS_Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white" alt="Lambda" />
  <img src="https://img.shields.io/badge/Amazon_EC2-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white" alt="EC2" />
  <img src="https://img.shields.io/badge/Amazon_EBS-569A31?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="EBS" />
  <img src="https://img.shields.io/badge/Python_Boto3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Status" />
</p>

<p align="center">
  <a href="https://youtu.be/Kx_S4AqvnjA">
    <img src="https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch Video on YouTube" />
  </a>
</p>

<p align="center">
  <img src="./public/CloudWatch.gif" alt="AWS EBS Snapshot Cost Optimization Animation" />
</p>

---

## 1. Objective & Architecture Overview

The objective of this project is to automate **AWS Cloud Cost Optimization** by identifying and deleting orphaned or stale **EBS Snapshots** using a serverless **AWS Lambda** function written in Python (`boto3`).

### Architecture Highlights
- **VPC & Compute:** Custom VPC (`costopt-vpc`) in `us-east-1` hosting an EC2 instance (`SANDBOXCOSTOPT01`, `t3.micro`) with an 8 GiB `gp3` EBS volume and snapshot.
- **Serverless Automation:** Lambda function `SNAPSHOT-COST-OPT` with timeout increased from the default **3 seconds to 10 seconds** to handle EC2/EBS API calls reliably.
- **Least-Privilege IAM:** Two custom inline policies attached to the Lambda execution role (`cost-opt-ebs` for `DescribeSnapshots`/`DeleteSnapshot`, and `ec2-perms` for `DescribeVolumes`/`DescribeInstances`).
- **Automated Cleanup Logic:** Retains snapshots for active attached volumes and automatically deletes snapshots whose volumes are deleted or detached.

---

## 2. AWS Services & Concepts Reference

<details>
<summary><strong>AWS Services & Concepts Details (Click to Expand)</strong></summary>

- **AWS Lambda:** Serverless compute service that runs Python (`boto3`) code on demand without provisioning servers. Default timeout is **3 seconds**, adjusted to **10 seconds** for multi-API EC2 queries.
- **Amazon EBS & Snapshots:** Incremental block-level backups stored in S3. Orphaned snapshots left behind after terminating EC2 instances or deleting volumes incur ongoing storage charges.
- **AWS IAM Inline Policies:** Custom JSON policies embedded directly in a role to enforce least-privilege access (`ec2:DescribeSnapshots`, `ec2:DeleteSnapshot`, `ec2:DescribeVolumes`, `ec2:DescribeInstances`).

</details>

---

## 3. End-to-End Implementation Steps

### Step 1: Create VPC & Networking Foundation

Provisioned a custom VPC (`costopt-vpc`) in `us-east-1` with a public subnet, Internet Gateway, and route table.

| Parameter            | Value                           |
| :------------------- | :------------------------------ |
| **VPC ID**           | `vpc-009....` (`costopt-vpc`)   |
| **Subnet ID**        | `subnet-0b4....` (`us-east-1a`) |
| **Internet Gateway** | `igw-0d0....`                   |
| **Route Table**      | `rtb-099....`                   |

<p align="center">
  <img src="public/01.png" alt="Create VPC Workflow" /><br>
  <em>Figure 1.1: VPC creation workflow confirming VPC, subnet, IGW, and route table provisioning.</em>
</p>

---

### Step 2: Launch EC2 Instance & Create EBS Snapshot

Launched EC2 instance `SANDBOXCOSTOPT01` (`t3.micro`) with an 8 GiB `gp3` EBS volume and created a test snapshot (`COST OPTMIZATION`).

| Parameter              | Value                            |
| :--------------------- | :------------------------------- |
| **Instance Name / ID** | `SANDBOXCOSTOPT01` (`i-094....`) |
| **Instance Type / AZ** | `t3.micro` / `us-east-1a`        |
| **EBS Volume ID**      | `vol-03f....` (8 GiB `gp3`)      |

<p align="center">
  <img src="public/03.png" alt="Instance Summary" /><br>
  <em>Figure 2.1: EC2 instance <code>SANDBOXCOSTOPT01</code> summary showing running state, VPC, and subnet association.</em>
</p>

<p align="center">
  <img src="public/04.png" alt="Create Snapshot from Volume" /><br>
  <em>Figure 2.2: Creating an EBS snapshot from volume <code>vol-03fc....</code>.</em>
</p>

<p align="center">
  <img src="public/05.png" alt="EBS Snapshots" /><br>
  <em>Figure 2.3: EBS snapshot <code>COST OPTMIZATION</code> created.</em>
</p>

---

### Step 3: Create Lambda Function & Update Timeout

Created the Python Lambda function `SNAPSHOT-COST-OPT` and updated the **General configuration** timeout from the default **3 secs** to **10 secs** so API calls to EC2/EBS do not time out.

| Parameter          | Value                                     |
| :----------------- | :---------------------------------------- |
| **Function Name**  | `SNAPSHOT-COST-OPT`                       |
| **Execution Role** | `SNAPSHOT-COST-OPT-role-x8bswl7u`         |
| **Memory**         | `128 MB`                                  |
| **Timeout**        | `10 secs` *(changed from default 3 secs)* |

<p align="center">
  <img src="public/06.png" alt="Lambda Function Created" /><br>
  <em>Figure 3.1: Lambda function <code>SNAPSHOT-COST-OPT</code> created.</em>
</p>

<p align="center">
  <img src="public/07.png" alt="Lambda Timeout 10s" /><br>
  <em>Figure 3.2: General configuration showing Timeout updated from 3 secs to 10 secs.</em>
</p>

### Step 4: Lambda Source Code

The cleanup logic is implemented in [src/snapshorts.py](src/snapshorts.py) using `boto3`:
- Fetches all self-owned EBS snapshots (`describe_snapshots`) and running EC2 instances (`describe_instances`).
- Deletes snapshots with no `VolumeId`, snapshots whose volume no longer exists (`InvalidVolume.NotFound`), or snapshots whose volume has no active `Attachments`.

---

## 4. IAM Permissions & Troubleshooting (Errors Faced)

By default, the Lambda execution role only has `AWSLambdaBasicExecutionRole` (CloudWatch Logs access). Testing the function revealed two `UnauthorizedOperation` errors, resolved by attaching custom inline policies.

### Error 1: Unauthorized `DescribeSnapshots` & `DeleteSnapshot`
- **Error:** `An error occurred (UnauthorizedOperation) when calling the DescribeSnapshots operation`
- **Fix:** Created inline policy **`cost-opt-ebs`** on role `SNAPSHOT-COST-OPT-role-x8bswl7u` granting `ec2:DescribeSnapshots` and `ec2:DeleteSnapshot`.

<p align="center">
  <img src="public/08.png" alt="Error 1 DescribeSnapshots" /><br>
  <em>Figure 4.1: <code>UnauthorizedOperation</code> error when calling <code>DescribeSnapshots</code>.</em>
</p>

<p align="center">
  <img src="public/09.png" alt="Add Inline Policy" /><br>
  <em>Figure 4.2: Navigating to IAM Role → Add permissions → Create inline policy.</em>
</p>

<p align="center">
  <img src="public/10.png" alt="Policy cost-opt-ebs Created" /><br>
  <em>Figure 4.3: Custom inline policy <code>cost-opt-ebs</code> (<code>DescribeSnapshots</code>, <code>DeleteSnapshot</code>) attached.</em>
</p>

---

### Error 2: Unauthorized `DescribeInstances` & `DescribeVolumes`
- **Error:** `An error occurred (UnauthorizedOperation) when calling the DescribeInstances operation`
- **Fix:** Created inline policy **`ec2-perms`** granting `ec2:DescribeInstances` and `ec2:DescribeVolumes`.

<p align="center">
  <img src="public/11.png" alt="Error 2 DescribeInstances" /><br>
  <em>Figure 4.4: <code>UnauthorizedOperation</code> error when calling <code>DescribeInstances</code>.</em>
</p>

<p align="center">
  <img src="public/12.png" alt="Policy ec2-perms Created" /><br>
  <em>Figure 4.5: Custom inline policy <code>ec2-perms</code> (<code>DescribeInstances</code>, <code>DescribeVolumes</code>) attached.</em>
</p>

---

## 5. Verification & Test Scenarios

### Scenario 1: Volume Attached to Running EC2 Instance (Snapshot Retained)
<p align="center">
  <img src="public/13.png" alt="Scenario 1 Rule" />
</p>

<p align="center">
  <img src="public/14.png" alt="Scenario 1 Output" /><br>
  <em>Figure 5.1: Lambda executed in <code>854.45 ms</code> and retained the snapshot because its volume is attached to the running EC2 instance.</em>
</p>

---

### Scenario 2: Associated Volume Deleted (Snapshot Deleted)
<p align="center">
  <img src="public/15.png" alt="Scenario 2 Rule" />
</p>

<p align="center">
  <img src="public/16.png" alt="Scenario 2 Output" /><br>
  <em>Figure 5.2: Log output confirming deletion: <code>Deleted EBS snapshot snap-06e53190f43d6aa54 as its associated volume was not found.</code></em>
</p>

---

### Scenario 3: Volume Detached from EC2 Instance (Snapshot Deleted)
<p align="center">
  <img src="public/17.png" alt="Scenario 3 Rule" />
</p>

<p align="center">
  <img src="public/18.png" alt="Scenario 3 Output" /><br>
  <em>Figure 5.3: Log output confirming deletion: <code>Deleted EBS snapshot snap-068e857453073f1ed as it was taken from a volume not attached to any running instance.</code></em>
</p>

---

## 6. Video Tutorial & Walkthrough

> [!TIP]
> 📺 **Watch the complete step-by-step video walkthrough on YouTube:**
>
> [![Watch Video on YouTube](https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube)](https://youtu.be/Kx_S4AqvnjA)
