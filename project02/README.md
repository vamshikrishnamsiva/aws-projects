# AWS S3 Static Website Hosting

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/Amazon_S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white" alt="S3" />
  <img src="https://img.shields.io/badge/Static_Website-Serverless-blue?style=for-the-badge&logo=html5&logoColor=white" alt="Static Website" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Status" />

  <p align="center">
  <a href="https://youtu.be/goPLtLPoaFs">
    <img src="https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch Video on YouTube" />
  </a>
</p>

</p>

![S3 Storage Classes](public/S3StorageClassess.png)
---
<details>
<summary><strong>Project 07: Static Website Hosting on Amazon S3 with CloudFront & Origin Access Control (OAC) (Click here to expand)</strong></summary>
<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/Amazon_S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white" alt="Amazon S3" />
  <img src="https://img.shields.io/badge/Amazon_CloudFront-8C4FFF?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="Amazon CloudFront" />
  <img src="https://img.shields.io/badge/OAC-Private_Origin-blue?style=for-the-badge" alt="Origin Access Control" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Status" />
</p>

<p align="center">
  <a href="../project07/README.md">
    <img src="https://img.shields.io/badge/Project_07-View_Repo_%26_Docs-181717?style=for-the-badge&logo=github&logoColor=white" alt="View Project 07 Repo" />
  </a>
</p>

<p align="center">
  <a href="../project07/README.md">
    <img src="../project07/public/S3_cloudfront.gif" alt="Amazon S3 and CloudFront OAC Architecture Animation" />
  </a>
</p>
</details>

---

## Table of Contents
- [AWS S3 Static Website Hosting](#aws-s3-static-website-hosting)
  - [](#)
  - [Table of Contents](#table-of-contents)
  - [1. Objective \& Architecture Overview](#1-objective--architecture-overview)
    - [Architecture Highlights](#architecture-highlights)
  - [2. AWS S3 Concepts Reference](#2-aws-s3-concepts-reference)
    - [1. Amazon S3 (Simple Storage Service)](#1-amazon-s3-simple-storage-service)
    - [2. S3 Bucket](#2-s3-bucket)
    - [3. S3 Static Website Hosting](#3-s3-static-website-hosting)
    - [4. Bucket Policy](#4-bucket-policy)
    - [5. Block Public Access](#5-block-public-access)
    - [6. S3 Storage Classes](#6-s3-storage-classes)
  - [3. End-to-End Implementation Steps](#3-end-to-end-implementation-steps)
    - [Step 1: Create an S3 Bucket](#step-1-create-an-s3-bucket)
      - [Bucket Configuration Summary](#bucket-configuration-summary)
      - [Visual Reference](#visual-reference)
    - [Step 2: Upload Website Files to the Bucket](#step-2-upload-website-files-to-the-bucket)
      - [Files Uploaded](#files-uploaded)
      - [Visual Reference](#visual-reference-1)
    - [Step 3: Enable Static Website Hosting](#step-3-enable-static-website-hosting)
      - [Static Website Hosting Configuration](#static-website-hosting-configuration)
      - [Visual Reference](#visual-reference-2)
    - [Step 4: Disable Block Public Access](#step-4-disable-block-public-access)
      - [Visual Reference](#visual-reference-3)
    - [Step 5: Attach a Public Read Bucket Policy](#step-5-attach-a-public-read-bucket-policy)
      - [Visual Reference](#visual-reference-4)
  - [4. Website Verification](#4-website-verification)
    - [Web Application Source Code](#web-application-source-code)
  - [5. Troubleshooting \& Issues Faced (Lessons Learned)](#5-troubleshooting--issues-faced-lessons-learned)
    - [Issue 1: 403 Forbidden After Enabling Static Website Hosting](#issue-1-403-forbidden-after-enabling-static-website-hosting)
  - [6. Video Tutorial \& Walkthrough](#6-video-tutorial--walkthrough)

---

## 1. Objective & Architecture Overview

The objective of this project is to host a static website on **Amazon S3** without any servers, EC2 instances, or load balancers. Files stored in an S3 bucket are served directly over HTTP via the S3 static website endpoint — making it a fully serverless, cost-effective, and low-maintenance deployment model.

### Architecture Highlights
- **Amazon S3 Bucket:** `prod-portfolio-086` — stores the website's HTML and CSS files.
- **Static Website Hosting:** Enabled on the bucket with `index.html` as the index document.
- **Public Access:** Block Public Access settings are fully disabled and a bucket policy grants `s3:GetObject` to all principals (`*`).
- **Website Endpoint:** `http://prod-portfolio-086.s3-website-us-east-1.amazonaws.com`
- **No Servers Required:** The browser sends an HTTP request directly to the S3 static website endpoint, which serves the file from the bucket.

---

## 2. AWS S3 Concepts Reference

<details>
<summary><strong>AWS S3 Concepts Details (Click to Expand)</strong></summary>

### 1. Amazon S3 (Simple Storage Service)
- AWS's object storage service that stores data as objects (files) inside containers called **buckets**.
- Designed for 99.999999999% (11 nines) durability.

### 2. S3 Bucket
- A container for storing objects. Bucket names must be globally unique across all AWS accounts.
- Namespace can be global or account-regional.

### 3. S3 Static Website Hosting
- A built-in S3 feature that turns a bucket into a simple HTTP web server.
- Once enabled, S3 exposes a region-specific **website endpoint** (different from the REST API endpoint) that can serve HTML/CSS/JS files to browsers.
- Requires the index document (e.g., `index.html`) to be specified.

### 4. Bucket Policy
- A resource-based IAM policy attached directly to an S3 bucket.
- Used here to grant `s3:GetObject` permission to all principals (`"Principal": "*"`) so any browser can read the website files.

### 5. Block Public Access
- S3's safety layer that can override bucket policies and ACLs to prevent accidental public exposure.
- Must be **disabled** at the bucket level before a public-read bucket policy can take effect.

### 6. S3 Storage Classes
- S3 offers multiple storage classes optimised for different access patterns and cost requirements:

| Storage Class                  | Use Case                                   |
| ------------------------------ | ------------------------------------------ |
| **S3 Standard**                | Frequently accessed data                   |
| **Intelligent-Tiering**        | Unknown or changing access patterns        |
| **Standard-IA**                | Infrequently accessed, but rapid retrieval |
| **One Zone-IA**                | Infrequently accessed, single AZ           |
| **Glacier**                    | Archive, retrieval in minutes              |
| **Glacier Deep Archive**       | Long-term archive, retrieval in hours      |
| **Reduced Redundancy Storage** | Non-critical reproducible data (legacy)    |

</details>

---

## 3. End-to-End Implementation Steps

### Step 1: Create an S3 Bucket

An S3 bucket is created with a globally unique name in the `us-east-1` (N. Virginia) region. **ACLs are disabled** (recommended) so that access is controlled exclusively via bucket policies.

#### Bucket Configuration Summary
| Parameter               | Value                           |
| ----------------------- | ------------------------------- |
| **Bucket Name**         | `prod-portfolio-086`            |
| **Namespace**           | Global                          |
| **Region**              | `us-east-1` (N. Virginia)       |
| **Object Ownership**    | ACLs disabled (recommended)     |
| **Bucket Versioning**   | Enabled                         |
| **Block Public Access** | Disabled (configured in Step 4) |

#### Visual Reference
![Create Bucket – Name & Ownership](public/01.png)
*Figure 1.1: Setting bucket name `prod-portfolio-086` with Global namespace and ACLs disabled.*

![Bucket Versioning Enabled](public/02.png)
*Figure 1.2: Enabling bucket versioning to preserve, retrieve, and restore every version of every object.*

---

### Step 2: Upload Website Files to the Bucket

The website source files (`index.html` and `style.css`) from the `src/` folder are uploaded directly to the bucket using the S3 console drag-and-drop upload interface.

#### Files Uploaded
| File         | Type      | Size   |
| ------------ | --------- | ------ |
| `index.html` | text/html | 2.1 KB |
| `style.css`  | text/css  | 3.0 KB |

#### Visual Reference
![Upload Files](public/03.png)
*Figure 2.1: Uploading `index.html` and `style.css` to bucket `prod-portfolio-086`.*

![Upload Success](public/04.png)
*Figure 2.2: Upload status confirming both files succeeded (2 files, 5.2 KB, 100%).*

---

### Step 3: Enable Static Website Hosting

Navigate to the bucket's **Properties** tab and enable **Static website hosting**. Set the hosting type to **Host a static website** and specify `index.html` as the index document.

#### Static Website Hosting Configuration
| Parameter                   | Value                                                          |
| --------------------------- | -------------------------------------------------------------- |
| **Static website hosting**  | Enabled                                                        |
| **Hosting type**            | Host a static website                                          |
| **Index document**          | `index.html`                                                   |
| **Error document**          | `error.html` (optional)                                        |
| **Bucket website endpoint** | `http://prod-portfolio-086.s3-website-us-east-1.amazonaws.com` |

#### Visual Reference
![Edit Static Website Hosting – Hosting Type](public/05.png)
*Figure 3.1: Enabling static website hosting and selecting "Host a static website" with index document `index.html`.*

![Edit Static Website Hosting – Index Document](public/06.png)
*Figure 3.2: Confirming `index.html` as the index document and `error.html` as the optional error document.*

![Static Website Hosting Enabled & Endpoint](public/07.png)
*Figure 3.3: Static website hosting enabled — S3 bucket website endpoint is now live at `http://prod-portfolio-086.s3-website-us-east-1.amazonaws.com`.*

---

### Step 4: Disable Block Public Access

By default, all S3 buckets block public access. To allow anonymous browser reads, all four **Block Public Access** checkboxes must be **unchecked** and saved.

> [!IMPORTANT]
> Block Public Access must be fully disabled before a public-read bucket policy can take effect. Skipping this step will cause a `403 Forbidden` error even after the bucket policy is applied.

#### Visual Reference
![Edit Block Public Access](public/09.png)
*Figure 4.1: Unchecking all four Block Public Access options for bucket `prod-portfolio-086` and clicking "Save changes".*

---

### Step 5: Attach a Public Read Bucket Policy

Navigate to the bucket's **Permissions** tab and attach the following JSON bucket policy. This grants `s3:GetObject` to **all principals** (`*`), making every object in the bucket publicly readable.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": [
                "s3:GetObject"
            ],
            "Resource": [
                "arn:aws:s3:::prod-portfolio-086/*"
            ]
        }
    ]
}
```

> [!TIP]
> Replace `prod-portfolio-086` with your actual bucket name when reusing this policy. The `/*` at the end of the ARN applies the permission to all objects inside the bucket.

#### Visual Reference
![Edit Bucket Policy](public/10.png)
*Figure 5.1: Pasting the `PublicReadGetObject` bucket policy targeting `arn:aws:s3:::prod-portfolio-086/*` in the policy editor.*

---

## 4. Website Verification

After completing all five steps, navigating to the S3 static website endpoint in a browser loads the hosted website successfully.

**Website Endpoint:** `http://prod-portfolio-086.s3-website-us-east-1.amazonaws.com/src/`

![Live Website](public/11.png)
*Figure 6.1: The static website `mycloudsite` live and served directly from Amazon S3 — "This page is served straight from Amazon S3."*

### Web Application Source Code
The website is built with two files — [src/index.html](./src/index.html) and [src/style.css](./src/style.css) — demonstrating a fully serverless static site:
- **No servers to patch or restart** — just files in a bucket served over HTTP.
- **Durable storage** — S3 is built for 99.999999999% object durability.
- **Pay per use** — billed only for storage and requests.
- **Easy updates** — upload a new file with `aws s3 cp` and the site updates instantly.

---

## 5. Troubleshooting & Issues Faced (Lessons Learned)

### Issue 1: 403 Forbidden After Enabling Static Website Hosting
- **Symptoms:** After enabling static website hosting and navigating to the S3 endpoint, the browser returned a `403 Forbidden` / `AccessDenied` error.
- **Root Cause:** Even though static website hosting was enabled, the S3 bucket's **Block Public Access** settings were still active, preventing the bucket policy from granting public read access. Without both settings configured correctly, S3 blocks all anonymous requests.
- **Solution:** Two steps were required in sequence:
  1. **Disable Block Public Access** — navigated to the bucket's **Permissions** tab, clicked **Edit** on Block Public Access, unchecked all four options, and saved.
  2. **Attach Bucket Policy** — added the `PublicReadGetObject` JSON policy granting `s3:GetObject` to `"Principal": "*"` on `arn:aws:s3:::prod-portfolio-086/*`.

  After both steps were complete, the website loaded successfully.

  > [!NOTE]
  > The `403 Forbidden` error is the most common issue when setting up S3 static website hosting. Always ensure Block Public Access is fully disabled **before** saving the bucket policy — the order matters.

![403 Forbidden Error](public/08.png)
*Figure 7.1: The `403 Forbidden – AccessDenied` error encountered before disabling Block Public Access and attaching the bucket policy.*

---

## 6. Video Tutorial & Walkthrough

> [!TIP]
> 📺 **Watch the complete step-by-step video walkthrough on YouTube:**
>
> [![Watch Video on YouTube](https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube)](https://youtu.be/goPLtLPoaFs)