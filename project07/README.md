# Static Website Hosting on Amazon S3 with CloudFront & Origin Access Control (OAC)

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
  <img src="https://img.shields.io/badge/Amazon_S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white" alt="Amazon S3" />
  <img src="https://img.shields.io/badge/Amazon_CloudFront-8C4FFF?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="Amazon CloudFront" />
  <img src="https://img.shields.io/badge/OAC-Private_Origin-blue?style=for-the-badge" alt="Origin Access Control" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" alt="Status" />
</p>

<p align="center">
  <a href="https://youtu.be/wcj3o_-5QVA">
    <img src="https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch Video on YouTube" />
  </a>
</p>

<p align="center">
  <img src="./public/S3_cloudfront.gif" alt="Amazon S3 and CloudFront OAC Architecture Animation" />
</p>

---

## 1. Objective & Architecture Overview

The objective of this project is to host a static website (`mycloudsite`) securely on **Amazon S3** while delivering it globally over **HTTPS** with low latency through **Amazon CloudFront**.

Instead of making the S3 bucket public, **Block All Public Access** remains enabled. Direct requests to the S3 website endpoint are denied (`403 Forbidden`), and all user traffic is routed exclusively through CloudFront edge locations using **Origin Access Control (OAC)** and a CloudFront-only S3 bucket policy.

### Architecture Highlights
- **Private S3 Origin:** Bucket `m...-s...-o...` in `us-east-1` storing [src/index.html](src/index.html) and [src/style.css](src/style.css) under the `/src` prefix with **Block all public access: On**.
- **Global CDN & HTTPS:** CloudFront distribution (`E3UX...`) serving content globally at `https://d....c....n..` using CloudFront's default SSL/TLS certificate.
- **Origin Access Control (OAC):** Authenticates CloudFront requests to the S3 REST endpoint (`m...-s...-o....s3.us-east-1.amazonaws.com`) with origin path `/src` so the bucket stays completely private.
- **Edge Caching:** Static assets are cached at AWS edge locations, reducing origin load and improving response times for end users.

---

## 2. AWS Services & Concepts Reference

<details>
<summary><strong>AWS Services & Concepts Details (Click to Expand)</strong></summary>

- **Amazon S3 (Simple Storage Service):** Object storage service used here as the private origin for static website files (`index.html`, `style.css`). Keeping **Block all public access** enabled prevents unauthorized direct access to the bucket.
- **Amazon CloudFront:** Global Content Delivery Network (CDN) that caches static content at edge locations worldwide and enforces HTTPS delivery using a default SSL/TLS certificate.
- **Origin Access Control (OAC):** The recommended AWS mechanism for securing S3 origins behind CloudFront. It signs requests from CloudFront to S3 so only the authorized CloudFront distribution can read objects via the S3 bucket policy.
- **S3 Website Endpoint vs. S3 REST Endpoint:** An S3 static website endpoint (`s3-website-us-east-1.amazonaws.com`) only supports HTTP and requires public bucket access, whereas the S3 REST API endpoint (`s3.us-east-1.amazonaws.com`) works with **OAC** to keep the bucket private and serve content securely over HTTPS via CloudFront.

</details>

---

## 3. End-to-End Implementation Steps

### Step 1: Create Private S3 Bucket & Upload Static Website Files

Created the general-purpose S3 bucket `m...-s...-o...` in `us-east-1` (N. Virginia) with **Block all public access** enabled, and uploaded the static site files (`index.html` and `style.css`) into the `src/` folder.

| Parameter            | Value                                               |
| :------------------- | :-------------------------------------------------- |
| **Bucket Name**      | `m...-s...-o...`                                    |
| **AWS Region**       | `us-east-1` (US East - N. Virginia)                 |
| **Public Access**    | Blocked (Private Bucket)                            |
| **Uploaded Objects** | `src/index.html` (6.5 KB), `src/style.css` (6.4 KB) |

<p align="center">
  <img src="public/01.png" alt="S3 Bucket Created" /><br>
  <em>Figure 1.1: Amazon S3 console showing the <code>m...-s...-o...</code> bucket in <code>us-east-1</code>.</em>
</p>

<p align="center">
  <img src="public/02.png" alt="S3 Bucket Root Folder" /><br>
  <em>Figure 1.2: Bucket contents showing the <code>src/</code> folder.</em>
</p>

<p align="center">
  <img src="public/02.01.png" alt="Uploaded Static Website Files" /><br>
  <em>Figure 1.3: Static website files <code>index.html</code> and <code>style.css</code> uploaded inside <code>src/</code>.</em>
</p>

---

### Step 2: Verify Direct Public Access Is Blocked (403 Forbidden)

With **Static website hosting** enabled on the bucket properties, the S3 website endpoint (`http://m...-s...-o....s3-website-us-east-1.amazonaws.com`) is generated. Because **Block all public access** is turned ON and no public read policy is attached, accessing the S3 website endpoint directly returns **403 Forbidden (`AccessDenied`)**—confirming the origin is protected from direct public access.

<p align="center">
  <img src="public/03.png" alt="S3 Static Website Hosting Properties" /><br>
  <em>Figure 2.1: S3 bucket properties showing Static website hosting enabled and the bucket website endpoint.</em>
</p>

<p align="center">
  <img src="public/03.01.png" alt="Direct S3 Access Denied 403 Forbidden" /><br>
  <em>Figure 2.2: Direct browser request to the S3 website endpoint returning <code>403 Forbidden (AccessDenied)</code> because the bucket is private.</em>
</p>

---

### Step 3: Create CloudFront Distribution with Origin Access Control (OAC)

Created a standard **Amazon CloudFront** distribution (`E3UX...`) pointing to the S3 REST API origin domain (`m...-s...-o....s3.us-east-1.amazonaws.com`) with **Origin path** set to `/src` and **Origin access control settings (recommended)** enabled. Updated the S3 bucket policy to allow `s3:GetObject` exclusively from this CloudFront distribution.

| Parameter               | Value                                         |
| :---------------------- | :-------------------------------------------- |
| **Distribution ID**     | `E3UX...`                                     |
| **Distribution Domain** | `d....c....n..`                               |
| **Origin Domain**       | `m...-s...-o....s3.us-east-1.amazonaws.com`   |
| **Origin Path**         | `/src`                                        |
| **Origin Access**       | Origin Access Control (OAC) — CloudFront Only |
| **Default Root Object** | `index.html`                                  |
| **Status**              | `Enabled`                                     |

<p align="center">
  <img src="public/04.png" alt="CloudFront Distribution Enabled" /><br>
  <em>Figure 3.1: CloudFront Distributions dashboard showing distribution <code>E3UX...</code> in <code>Enabled</code> state.</em>
</p>

<p align="center">
  <img src="public/05.png" alt="CloudFront Edit Origin and OAC Settings" /><br>
  <em>Figure 3.2: CloudFront origin configuration with S3 REST endpoint, <code>/src</code> origin path, and Origin Access Control (OAC).</em>
</p>

---

### Step 4: Verify Live HTTPS Website Delivery via CloudFront

Accessing the CloudFront distribution domain (`https://d....c....n..`) in the browser delivers the static website over **HTTPS** from CloudFront edge locations while keeping the S3 origin bucket completely private.

<p align="center">
  <img src="public/06.png" alt="Live Website Delivered via CloudFront HTTPS" /><br>
  <em>Figure 4.1: Static website <code>mycloudsite</code> served securely over HTTPS via <code>d....c....n..</code>.</em>
</p>

---

## 4. Key Takeaways & Troubleshooting Notes

- **Use the S3 REST Endpoint for OAC:** When CloudFront displays the *"Use website endpoint"* banner because S3 static website hosting is enabled, keep the **S3 REST endpoint** (`<bucket>.s3.<region>.amazonaws.com`) if you want **Origin Access Control (OAC)** and a private bucket. Switching to the S3 website endpoint bypasses OAC and requires public bucket access.
- **AWS Account Verification for CloudFront:** New AWS accounts may encounter an account verification error when creating a CloudFront distribution for the first time; contacting AWS Support to verify the account resolves this and enables distribution creation.
- **Defense in Depth:** Combining **Block All Public Access** on S3 with **CloudFront OAC** ensures users can only access content over HTTPS through the CDN, never directly from S3.

---

## 5. Video Tutorial & Walkthrough

> [!TIP]
> 📺 **Watch the complete step-by-step video walkthrough on YouTube:**
>
> [![Watch Video on YouTube](https://img.shields.io/badge/YouTube-Watch%20Here-red?style=for-the-badge&logo=youtube)](https://youtu.be/wcj3o_-5QVA)
