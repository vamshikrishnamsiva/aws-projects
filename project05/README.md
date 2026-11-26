# AWS CloudWatch Alarm for EC2 CPU Utilization with SNS Email Notifications

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/Amazon_EC2-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white" alt="EC2" />
  <img src="https://img.shields.io/badge/Amazon_CloudWatch-FF4F8B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white" alt="CloudWatch" />
  <img src="https://img.shields.io/badge/Amazon_SNS-CC2264?style=for-the-badge&logo=amazonsns&logoColor=white" alt="SNS" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Status" />
</p>

<p align="center">
    <a href="https://youtu.be/I3rj_4BuBmk">
      <img src="https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch Video on YouTube" />
    </a>
  </p>
</p>

<p align="center">
  <img src="./public/CloudWatch.gif" alt="CloudWatch Alarm Animation" />
</p>


---

## 1. Objective & Architecture Overview

The objective of this project is to implement an automated health and performance monitoring solution on AWS using **Amazon CloudWatch** and **Amazon SNS**. 

An Amazon EC2 instance (`SANDBOXCWUSE1-01`) is deployed inside a dedicated Virtual Private Cloud (VPC). A metric-based CloudWatch alarm continuously monitors server compute consumption (`CPUUtilization`). When the CPU utilization breaches the **45% threshold** for 1 minute (1 datapoint within 1 minute), the alarm transitions from `OK` to `ALARM` state and automatically invokes an Amazon SNS topic action to broadcast an immediate high-priority email notification to DevOps and systems administrators.

### Architecture Highlights
- **VPC Networking:** Dedicated custom VPC in `us-east-1` equipped with an Internet Gateway, Subnet, and configured Route Table.
- **Compute Server:** Amazon EC2 instance `SANDBOXCWUSE1-01` running on `t3.micro` in Availability Zone `us-east-1a`.
- **Monitoring & Metrics:** Automated collection of standard EC2 metric `CPUUtilization` at 1-minute intervals.
- **Proactive Alarm:** CloudWatch Alarm `ALERT: CPU Utilization Reached 45%` evaluating whether `CPUUtilization >= 45%`.
- **Notification Pipeline:** Fully managed Amazon Simple Notification Service (SNS) topic connected to an authorized email subscription endpoint for immediate alerting.
- **Load Testing & Validation:** Python simulation script triggering arithmetic workloads to push CPU utilization past 45% (~49.62%) and verifying the full incident alert cycle.

---

## 2. AWS Monitoring & Infrastructure Concepts Reference

<details>
<summary><strong>AWS Monitoring & Infrastructure Concepts Details (Click to Expand)</strong></summary>

### 1. Amazon CloudWatch
- A native AWS monitoring and observability service designed for DevOps engineers, developers, site reliability engineers (SREs), and IT managers.
- Gathers monitoring and operational data in the form of logs, metrics, and events from 70+ AWS services, providing a unified view of resource health and system performance.

### 2. CloudWatch Metrics & Dimensions
- **Metric:** Time-ordered set of raw data points published to CloudWatch (e.g., `CPUUtilization`, `NetworkIn`, `DiskReadOps`).
- **Namespace:** Container for metrics (e.g., `AWS/EC2`).
- **Dimension:** A name/value pair that uniquely identifies a metric's origin (e.g., `InstanceId = i-0f6ad05201496f0c7`).
- **Statistic:** Aggregation of metric data over specified time windows (e.g., `Average`, `Maximum`, `Minimum`, `Sum`, `SampleCount`).

### 3. CloudWatch Alarms & Evaluation Periods
- Watches a single metric or math expression over time and performs one or more automated actions based on the value relative to a threshold.
- **Alarm States:**
  - `OK`: Metric is within the acceptable threshold.
  - `ALARM`: Metric has crossed the specified threshold condition.
  - `INSUFFICIENT_DATA`: Metric data collection is starting, missing, or not enough datapoints are available to determine status.
- **Evaluation Period & Datapoints:** Defines how many consecutive periods must breach the threshold before the alarm triggers (e.g., 1 out of 1 datapoints within 1 minute).

### 4. Amazon SNS (Simple Notification Service)
- A highly available, secure, fully managed pub/sub messaging service.
- **Topics:** Communication channels where publishers (like CloudWatch Alarms) send event messages.
- **Subscriptions:** Endpoints that subscribe to receive messages published to the topic (e.g., Email, SMS, AWS Lambda, HTTPS webhooks, SQS queues).

### 5. Amazon EC2 CPU Utilization
- Expresses the percentage of allocated EC2 compute units currently consumed by instance operating system processes.
- On burstable performance instances like `t3.micro`, baseline CPU performance is governed by CPU credits. Spikes sustained above baseline burn credits, making threshold monitoring critical for preventing performance throttling.

### 6. Amazon VPC Networking Foundation
- Provides network isolation with custom IPv4 CIDR blocks, custom subnets, routing rules, and Internet Gateways (IGW) for controlled inbound and outbound internet connectivity.

</details>

---

## 3. End-to-End Implementation Steps

### Step 1: Create an AWS VPC & Networking Foundation

A dedicated VPC is created using the VPC creation workflow in the `us-east-1` (N. Virginia) region. This isolates our monitoring target and ensures proper network routing.

#### VPC Configuration Summary
| Parameter                  | Value                                | Description                                    |
| :------------------------- | :----------------------------------- | :--------------------------------------------- |
| **VPC ID**                 | `vpc-02....`                         | Isolated virtual private cloud network         |
| **Subnet ID**              | `subnet-0e....`                      | Primary public subnet in `us-east-1a`          |
| **Internet Gateway (IGW)** | `igw-06....`                         | Provides bidirectional internet connectivity   |
| **Route Table ID**         | `rtb-0d....`                         | Default route table associated with the subnet |
| **DNS Settings**           | Enabled (`Hostnames` & `Resolution`) | Resolves public and private DNS hostnames      |

#### Visual Reference
![Create VPC Workflow Success](public/01.png)
*Figure 1.1: AWS VPC Creation Workflow confirming successful provisioning of VPC, Subnet, Internet Gateway, and Route Table.*

---

### Step 2: Launch EC2 Instance (`SANDBOXCWUSE1-01`)

An Amazon EC2 virtual machine is launched inside the newly provisioned VPC subnet to act as the server workload target.

#### EC2 Instance Configuration Summary
| Parameter           | Value                    | Purpose                                            |
| :------------------ | :----------------------- | :------------------------------------------------- |
| **Instance Name**   | `SANDBOXCWUSE1-01`       | Workload server identifier                         |
| **Instance ID**     | `i-0f6ad05201496f0c7`    | Unique AWS EC2 instance identifier                 |
| **Instance State**  | `Running`                | Active compute lifecycle state                     |
| **Instance Type**   | `t3.micro`               | 2 vCPUs, 1 GiB RAM (Burstable compute)             |
| **Public IPv4 DNS** | Assigned (`ec2-184-...`) | Public network access address for SSH connectivity |

#### Visual Reference
![EC2 Instance Running](public/02.png)
*Figure 2.1: EC2 Management Console displaying instance `SANDBOXCWUSE1-01` in `Running` state under Availability Zone `us-east-1a`.*

---

### Step 3: Configure Amazon SNS Topic & Email Subscription

To ensure instant alerts upon CPU anomalies, an Amazon Simple Notification Service (SNS) standard topic is configured with an email subscription.

> [!IMPORTANT]
> When adding an email subscription in Amazon SNS, AWS sends an automatic verification email with subject `AWS Notification - Subscription Confirmation`. You must click the **Confirm subscription** link inside the email; otherwise, notifications will remain in `Pending confirmation` and won't be delivered.

---

### Step 4: Create CloudWatch Metric Alarm for CPU Utilization

Navigate to **CloudWatch > Alarms > Create alarm**, select the metric under `AWS/EC2 > Per-Instance Metrics` for instance `SANDBOXCWUSE1-01`, and configure the threshold conditions.

#### Alarm Configuration Parameters
| Parameter           | Value                                | Details                                          |
| :------------------ | :----------------------------------- | :----------------------------------------------- |
| **Alarm Name**      | `ALERT: CPU Utilization Reached 45%` | Descriptive name for the alarm                   |
| **Namespace**       | `AWS/EC2`                            | EC2 metrics collection namespace                 |
| **Metric Name**     | `CPUUtilization`                     | Tracks percentage of CPU in use                  |
| **Threshold Value** | `45%`                                | Critical threshold mark                          |
| **Alarm Action**    | In alarm -> Send notification to SNS | Pushes alert payload to subscribed email address |

#### Visual Reference
![CloudWatch Alarms Dashboard](public/03.png)
*Figure 4.1: CloudWatch Alarms dashboard displaying `ALERT: CPU Utilization Reached 45%` with actions enabled and warning status.*

---

### Step 5: Simulate CPU Load & Trigger the Alarm

To test and validate the alert mechanism end-to-end, a CPU load is generated on the server using Python.

#### Visual Reference
![CPU Utilization Spike Graph](public/04.png)
*Figure 5.1: CloudWatch Alarm metric graph showing `CPUUtilization` climbing past the 45% threshold line (reaching up to 49.62%), successfully triggering the `ALARM` state.*

---

## 4. Verification & Notification Delivery

### 1. Metric Threshold Breach Analysis
As observed in **Figure 5.1**:
- **Baseline CPU:** Near idle (~0.1% to 1.5%).
- **Breach Event:** Arithmetic workload executed at 20:05 and 20:15 surged CPU utilization to **49.62%**.
- **Threshold Condition:** `CPUUtilization >= 45 for 1 datapoints within 1 minute (45)`.
- **Result:** Because `49.62% >= 45%`, the rule evaluated to `True`, flipping the alarm state from `OK` to `ALARM`.

### 2. Email Alert Payload Format
When the alarm breaches, Amazon SNS constructs and delivers an automated email notification:

```text
You are receiving this email because your Amazon CloudWatch Alarm "ALERT: CPU Utilization Reached 45%" in the US East (N. Virginia) region has entered the ALARM state....
```

---

<!-- ## 5. Security & Monitoring Best Practices Checklist

- [x] **Principle of Least Privilege for Monitoring:** Ensure CloudWatch agent roles and IAM identities only hold `cloudwatch:PutMetricData` and `sns:Publish` permissions.
- [x] **Evaluation Window Tuning:** For production environments, consider evaluating 2 or 3 consecutive datapoints (e.g., `2 out of 3 datapoints within 5 minutes`) to prevent transient short spikes from creating alert fatigue.
- [x] **Detailed Monitoring vs Basic Monitoring:** Standard EC2 metric frequency is 5 minutes (free tier). Detailed monitoring (1-minute intervals) provides faster alerting for critical production workloads.
- [x] **Automated Remediation with EC2 Actions:** CloudWatch Alarms can also trigger automated EC2 actions such as *Reboot*, *Stop*, or *Recover* instance if compute becomes unresponsive.
- [x] **Auto Scaling Group Integration:** Rather than relying solely on static notification alerts, connect alarms with Auto Scaling dynamic policies to scale horizontally under high load. -->

---

## 5. Video Tutorial & Walkthrough

> [!TIP]
> 📺 **Watch the complete step-by-step video walkthrough on YouTube:**
>
> [![Watch Video on YouTube](https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube)](https://youtu.be/I3rj_4BuBmk)
