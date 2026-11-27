# Deployment Decisions and Cost Estimates — HackForge (Azure Architecture)

**Project:** HackForge | **Course:** CSET489 SEO Mini-Project, Milestone I  
**Target Platform:** Microsoft Azure  
**Document Status:** PROPOSED (Preflight & Approval Phase)  
**Last Updated:** 2026-10-13  

---

## 1. Executive Summary & Objective

This document defines the architectural decisions, resource sizing, cost estimates, security baselines, and evidence requirements for hosting the HackForge educational SEO prototype on **Microsoft Azure**.

The proposed deployment uses a clean **LEMP stack** (Linux Ubuntu 24.04/22.04 LTS + Nginx + PHP 8.3/8.2-FPM + MariaDB 10.11+) installed manually on an Azure Linux Virtual Machine. This satisfies the CSET489 handbook requirements (Items 7 & 8) for custom server management, terminal-based configuration, and verifiable evidence collection.

> **CRITICAL RULE:** No Azure resources will be provisioned, no domain registered, and no credit deducted until explicit student approval is granted.

---

## 2. Azure Account & Subscription Preflight

Before initiating any resource creation, the following account-level parameters must be confirmed:

| Parameter | Required Verification | Status / Student Confirmation Needed |
|---|---|---|
| **Subscription Type** | Azure for Students ($100 credit), Free Trial ($200 credit), or Pay-As-You-Go | Student Confirmation Required |
| **Credit Balance** | Check remaining active credit balance in [Azure Cost Management](https://portal.azure.com/#blade/Microsoft_Azure_CostManagement/Menu/costanalysis) | Student Confirmation Required |
| **Credit Expiration** | Verify days remaining before promotional credit expires | Student Confirmation Required |
| **B-Series Quota / vCPU Limit** | Verify Regional Quota for `Standard BS Family vCPUs` (minimum 2 vCPUs in selected region) | Student Confirmation Required |
| **Deployment Region** | Recommended: **Central India (Pune)** or **South India (Chennai)** for lowest latency to Indian student audience. Fallback: **East US** or **Southeast Asia** if quota-constrained | Proposed: Central India / South India |

---

## 3. Recommended Sizing & Resource Cost Breakdown

The workload is a student WordPress prototype serving informational guides and search landing pages. A burstable B-series instance provides optimal performance-to-cost ratio.

### Proposed Architecture Components:

1. **Virtual Machine:** `Standard_B1s` (1 vCPU, 1 GiB RAM) or `Standard_B2s` (2 vCPUs, 4 GiB RAM)
   - *Recommendation:* `Standard_B1s` is sufficient for initial setup and WordPress CLI/Nginx testing (~$10.50/mo in India regions). If running MariaDB, PHP-FPM, and WordPress caching simultaneously without swap thrashing, `Standard_B1ms` (1 vCPU, 2 GiB RAM, ~$20.80/mo) or `Standard_B2s` (~$41.60/mo) is recommended. With student credits, `Standard_B1ms` or `Standard_B1s` with 2 GB Linux swap is the most cost-effective.
2. **Operating System:** Ubuntu Server 24.04 LTS (Noble Numbat) or 22.04 LTS (Jammy Jellyfish) — Gen2 Image.
3. **OS Disk:** 30 GiB Standard SSD (`E4`) or Premium SSD (`P4`). Standard SSD minimizes monthly credit burn (~$2.40/mo).
4. **Networking:**
   - 1 Virtual Network (`vnet-hackforge`, `10.0.0.0/16`) + 1 Subnet (`snet-web`, `10.0.1.0/24`) — Free.
   - 1 Static Public IP (Standard SKU, IPv4) — ~$3.65/mo.
   - 1 Network Security Group (`nsg-hackforge-web`) — Free.
5. **Egress Bandwidth:** First 100 GB/month outbound internet egress is free on Azure.

### Estimated Monthly Running Cost (INR & USD Estimates):

| Resource | Sizing / Tier | Estimated Monthly Cost (USD) | Estimated Monthly Cost (INR @ ₹83/$) | Notes |
|---|---|---|---|---|
| **Compute (VM)** | `Standard_B1ms` (1 vCPU, 2 GB RAM) | ~$20.80 | ~₹1,725 | Burstable CPU; ideal for LEMP stack with buffer |
| *(Alternative Compute)* | `Standard_B1s` (1 vCPU, 1 GB RAM + 2GB swap) | ~$10.50 | ~₹870 | Lowest cost baseline; requires swap configuration |
| **Storage (OS Disk)** | 30 GiB Standard SSD (Locally Redundant) | ~$2.40 | ~₹200 | Includes OS and WordPress uploads |
| **Public IP** | Standard Static IPv4 | ~$3.65 | ~₹300 | Required for direct SSH & Cloudflare origin point |
| **Network Security Group** | Inbound/Outbound Rules | $0.00 | ₹0 | Azure platform feature |
| **Data Egress** | First 100 GB/mo free | $0.00 | ₹0 | Prototype traffic will easily remain under 100 GB |
| **Total Estimated Azure Cost** | `Standard_B1ms` profile | **~$26.85 / month** | **~₹2,225 / month** | Covered by Azure Student ($100 credit lasts ~3.5 months) |

*Note: If testing is run over 2 weeks for assignment submission, the actual consumed credit will be ~$13–$15 (~₹1,100).*

---

## 4. Security Architecture & Credential Protection

### A. Network Security Group (NSG) Rules:
- **Rule 100 (Inbound SSH):** Port 22 allowed **only** from the student's current public IP address (`<STUDENT_PUBLIC_IP>/32`).
- **Rule 200 (Inbound HTTP):** Port 80 allowed for initial Let's Encrypt ACME HTTP-01 challenge.
- **Rule 210 (Inbound HTTPS):** Port 443 allowed for secure web traffic.
- **Rule 4000 (Default Deny):** All other inbound traffic blocked.

### B. Authentication & Secrets Handling:
- **SSH Authentication:** Ed25519 SSH Key Pair (`ssh-keygen -t ed25519 -C "hackforge-azure"`). Password authentication disabled in `sshd_config`.
- **Zero Secrets Disclosure:** Never paste private keys (`id_ed25519`), database passwords, or WordPress admin credentials into chat or repository files.
- **Environment & File Permissions:**
  - `wp-config.php` set to permissions `600` or `640` owned by `www-data:www-data`.
  - Database root secured via `mariadb-secure-installation`.

---

## 5. Cost Monitoring & Budget Alert Baseline

To prevent accidental credit exhaustion or unexpected credit cards charges:
1. **Azure Cost Alerts:** Configure an alert at **50% ($50)** and **80% ($80)** of total credit in Azure Cost Management.
2. **Auto-Shutdown:** Enable scheduled auto-shutdown in the VM settings (e.g., auto-shutdown at 02:00 AM IST) during non-testing periods if maximum credit conservation is needed.
3. **Deallocation Awareness:** Note that stopping a VM from inside the OS (`sudo poweroff`) does not stop compute billing; the VM must be in the `Deallocated` state in the Azure Portal or via Azure CLI to pause compute charges.

---

## 6. Backup & Rollback Plan

| Failure Scenario | Mitigation & Rollback Procedure |
|---|---|
| **VM configuration error or corrupted package install** | Delete the resource group (`rg-hackforge-prod`) and recreate clean VM via scripted template. |
| **Database corruption or failed migration** | Nightly `mysqldump` to `/var/backups/hackforge_db.sql` before running updates; Azure OS Disk snapshot before major changes. |
| **Credit exhaustion** | Azure stops compute automatically on sponsored student accounts without charging credit cards unless explicitly upgraded. |
| **Domain or DNS misconfiguration** | DNS records can be pointed back to a temporary testing server or kept in DNS-only mode while troubleshooting. |

---

## 7. Evidence Collection Mapping for CSET489

| Evidence Requirement | Required Azure / Server Artifact | Target Directory |
|---|---|---|
| **Azure VM Provisioned** | Portal screenshot showing VM overview, region, OS (Ubuntu), and Standard IP | `evidence/deployment/01_azure_vm_overview.png` |
| **NSG Security Rules** | Screenshot showing Port 22 restricted to student IP, 80/443 open | `evidence/deployment/02_azure_nsg_rules.png` |
| **SSH Terminal Login** | Terminal showing SSH login with public key (username visible, secrets hidden) | `evidence/deployment/03_ssh_terminal_login.png` |
| **Stack Service Status** | `systemctl status nginx mariadb php-fpm` showing active (running) | `evidence/deployment/04_lemp_services_active.png` |
| **Nginx Syntax Validation** | Terminal output of `sudo nginx -t` (syntax ok, test successful) | `evidence/deployment/05_nginx_test_ok.png` |
| **WordPress Database Setup** | Terminal log of database & user creation (`hackforge_wp`, passwords redacted) | `evidence/deployment/06_db_setup_log.txt` |
| **WordPress Live Screen** | Web browser showing clean WordPress installation at IP / Domain with SSL | `evidence/deployment/07_wordpress_live.png` |
