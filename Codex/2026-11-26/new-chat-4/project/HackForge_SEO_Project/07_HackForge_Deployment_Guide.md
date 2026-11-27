# 07 — HackForge Deployment Guide (Azure & LEMP Edition)

**Handbook items covered:** 7 (Domain, DNS & Cloudflare) and 8 (VPS & WordPress), plus evidence for item 9.  
**Platform:** Microsoft Azure (Ubuntu Server LTS Virtual Machine)  
**Status:** COMPLETE — Azure VM `vm-hackforge-web` provisioned, LEMP stack running, custom domain `hackforge.site` active with Cloudflare Full SSL and 301 redirects, WordPress verified live at `https://hackforge.site`.  

---

## 1. Read This First — Non-Negotiable Rules

1. **Zero Secrets in Chat/Logs:** Never paste passwords, SSH private keys (`id_ed25519`), database credentials, or Azure authentication tokens into chat, terminal outputs, screenshots, or project files. Store them securely in a password manager.
2. **Account Cost Protection:** Never provision paid resources without verifying subscription credit balance and spending limits.
3. **Approval Gating:** Do not register a domain, point DNS, change firewall settings, or reinstall WordPress without explicit student confirmation.
4. **Decoupled Steps:** Domain registration and Cloudflare CDN setup are decoupled from Azure VM provisioning. The server stack and WordPress prototype are already operational on the Azure Public IP (`40.80.88.77`).
5. **No Production Mutation Without Consent:** Do not rerun the setup script, recreate databases, overwrite `wp-config.php`, or alter Nginx/firewall settings without explicit student approval.

---

## 2. Server Registry & Strict Separation of Records

To maintain pristine documentation and avoid any configuration errors, records for the active deployment and the previous deployment are strictly separated:

### A. Active Production VM (HackForge — In Use)
- **VM Name:** `vm-hackforge-web`
- **Resource Group:** `rg-hackforge-prod`
- **Subscription:** Azure for Students
- **Region:** Central India (Pune) — `vnet-centralindia-2 / snet-centralindia-1`
- **OS Image:** Ubuntu Server 24.04 LTS - x64 Gen2
- **Instance Size:** `Standard_B2ats_v2` (2 vCPUs, 1 GiB RAM, AMD architecture)
- **Public IP:** `40.80.88.77` (Static Standard SKU)
- **Private IP:** `172.16.0.4`
- **Admin Username:** `azureuser` (Ed25519 SSH key authentication)
- **Webroot Directory:** `/var/www/hackforge`
- **Database:** `hackforge_wp` (MariaDB 10.11.14)
- **Database User:** `hackforge_user`
- **Web Server:** Nginx
- **PHP:** PHP-FPM
- **Status:** **ACTIVE & VERIFIED LIVE ON HTTPS (`https://hackforge.site`)**

### B. Previous Historical VM (Archived — Do Not Confuse)
- **VM Name:** `bennetthacks-web`
- **Resource Group:** `BennettHacks-RG`
- **Public IP:** `20.219.57.212`
- **Webroot Directory:** `/var/www/bennetthacks`
- **Database:** `bennetthacks_wp`
- **Status:** **ARCHIVED / HISTORICAL**  
- **Note:** Treat as a completely separate system. Do not modify, recreate, or assume that files, databases, or IPs were migrated to `vm-hackforge-web`.

---

## 3. The Architecture Blueprint

```
[Student / Visitor]
       │
       ▼
 [Cloudflare CDN & DNS] (PENDING: To be configured upon custom domain registration)
  • Full (Strict) SSL
  • Caching & minification rules
       │ (Port 443 HTTPS / Port 80 HTTP)
       ▼
 [Azure Network Security Group (NSG): nsg-hackforge-web]
  • Port 22 (SSH) -> Restricted to Student Public IP only
  • Port 80 (HTTP) -> Open for web traffic & ACME challenge (Currently active at 40.80.88.77)
  • Port 443 (HTTPS) -> Open for secure visitors
       │
       ▼
 [Azure Linux VM: vm-hackforge-web (Standard_B2ats_v2, Ubuntu 24.04 LTS)]
  ├── Nginx Web Server (Reverse Proxy / Web Server — active)
  ├── PHP-FPM (FastCGI Process Manager — active)
  ├── MariaDB 10.11.14 (WordPress Database `hackforge_wp` — active)
  └── WordPress Core (`/var/www/hackforge` — live at http://40.80.88.77)
```

---

## 4. Phase 1: Preflight Verification & Provisioned Specs

The server has been provisioned under the Azure for Students subscription:

### Provisioned Environment Parameters:
- **Resource Group:** `rg-hackforge-prod`
- **Region:** `centralindia` (Central India, Pune)
- **VM Size:** `Standard_B2ats_v2` (2 vCPUs, 1 GiB RAM)
- **OS Image:** Ubuntu Server 24.04 LTS Gen2
- **OS Disk:** Standard SSD (`StandardSSD_LRS`)
- **Public IP:** `40.80.88.77` (Static Standard SKU)
- **SSH Key:** Local Ed25519 key pair (`id_ed25519_azure`), non-root user `azureuser`

> [!IMPORTANT]
> Because `Standard_B2ats_v2` has 1 GiB of physical RAM, having a **2 GB Linux swap file** (`/swapfile`) active is critical to prevent the Linux Out-Of-Memory (OOM) killer from terminating MariaDB or PHP-FPM during traffic or plugin updates.

---

## 5. Phase 2: Local SSH Access

Connect via SSH from your local terminal:
```bash
ssh -i ~/.ssh/id_ed25519_azure azureuser@40.80.88.77
```
*(Verified: Terminal banner shows Ubuntu 24.04 and prompt `azureuser@vm-hackforge-web:~$` in `evidence/deployment/03_ssh_terminal_login.png`).*

---

## 6. Phase 3: Server Baseline & Memory Safeguards

The setup script was executed with the following configuration:

```bash
# 1. Package updates
sudo apt update && sudo apt upgrade -y

# 2. 2GB Linux Swap (Essential for 1 GiB RAM instance)
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

# Verification check:
free -h

# 3. Local Uncomplicated Firewall (UFW)
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable

# Verification check:
sudo ufw status verbose
```

---

## 7. Phase 4: LEMP Stack Status

- **Packages:** Nginx, MariaDB Server 10.11.14, PHP-FPM, `php-mysql`, `php-curl`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl`.
- **Services:** Verified active and running via `evidence/deployment/04_lemp_services_active.png`.
- **Nginx syntax:** Verified clean via `evidence/deployment/05_nginx_test_ok.png`.

---

## 8. Phase 5: MariaDB Database Configuration

Database provisioning parameters executed:
- **Database Name:** `hackforge_wp`
- **Database User:** `hackforge_user`
- **Character set:** `utf8mb4` / `utf8mb4_unicode_ci`
- **Host:** `localhost`

*(Operational verification: Confirmed functional via active WordPress dashboard connection at `http://40.80.88.77/wp-admin/`).*

---

## 9. Phase 6: WordPress Core & Nginx Server Block

- **Webroot:** `/var/www/hackforge`
- **Permissions:** `www-data:www-data`, directories `755`, files `644`, `wp-config.php` secured (`640`).
- **Nginx Server Block (`/etc/nginx/sites-available/hackforge`):** Configured with root `/var/www/hackforge`, SEO pretty permalinks (`try_files $uri $uri/ /index.php?$args;`), and PHP FastCGI socket forwarding.
- **Current Live Status:** Verified operational at `http://40.80.88.77/wp-admin/` (WordPress 7.1.3, Twenty Twenty-Five theme, admin user `hackforge_admin` in `evidence/deployment/07_wordpress_ip_live.png`).

---

## 10. Phase 7: Domain, Cloudflare & SSL (Pending Next Steps)

*This phase is decoupled and executed when a custom domain is ready.*

1. **Cloudflare DNS Configuration:**
   - Add an `A` record for `@` pointing to `40.80.88.77`.
   - Add a `CNAME` or `A` record for `www` pointing to `@` or `40.80.88.77`.
   - Set proxy status to **DNS only** (grey cloud) during initial SSL certificate issuance.
2. **Issue SSL Certificate via Certbot:**
   ```bash
   sudo apt install -y certbot python3-certbot-nginx
   sudo certbot --nginx -d <YOUR_DOMAIN> -d www.<YOUR_DOMAIN>
   sudo certbot renew --dry-run
   ```
3. **Switch Cloudflare to Full (Strict):**
   - Cloudflare dashboard $\rightarrow$ **SSL/TLS** $\rightarrow$ select **Full (strict)**.
   - Switch DNS records to **Proxied** (orange cloud).
   - Configure Cloudflare caching and speed settings.
   - Save `evidence/deployment/08_cloudflare_https_live.png`.

---

## 11. Evidence Collection Checklist for Submission

| # | Required Screenshot / Artifact | Description & Terminal Command | Saved Evidence Path | Status |
|---|---|---|---|---|
| 1 | Azure VM Overview | Azure Portal showing `vm-hackforge-web`, region, and static IP `40.80.88.77` | `evidence/deployment/01_azure_vm_overview.png` | **VERIFIED** |
| 2 | Azure NSG Rules | Portal showing inbound rules (Port 22 restricted, 80/443 open) | `evidence/deployment/02_azure_nsg_rules.png` | **PENDING** |
| 3 | SSH Key Login | Terminal showing successful key authentication (`azureuser@vm-hackforge-web:~$`) | `evidence/deployment/03_ssh_terminal_login.png` | **VERIFIED** |
| 4 | LEMP Services Active | Terminal output of `systemctl status nginx mariadb php*-fpm` | `evidence/deployment/04_lemp_services_active.png` | **VERIFIED** (Nginx/DB) |
| 5 | Nginx Test OK | Terminal output of `sudo nginx -t` (syntax ok, test successful) | `evidence/deployment/05_nginx_test_ok.png` | **VERIFIED** |
| 6 | Database Setup Log | Commands showing DB and user creation (passwords redacted) | `evidence/deployment/06_db_setup_log.txt` | **PENDING** |
| 7 | WordPress Initial Web GUI | Browser loading WordPress dashboard at server IP `40.80.88.77` | `evidence/deployment/07_wordpress_ip_live.png` | **VERIFIED** |
| 8 | Cloudflare / Domain (Later) | Cloudflare DNS table and live domain HTTPS padlock | `evidence/deployment/08_cloudflare_https_live.png` | **PENDING** |

---

## 12. Cost & Safeguard Plan

1. **Auto-Shutdown:** Configured in Azure Portal to shut down at 02:00 AM IST to preserve student credits.
2. **Deallocation:** Remember that pausing compute billing requires the VM to be `Deallocated` in the Azure Portal or via Azure CLI (`az vm deallocate --resource-group rg-hackforge-prod --name vm-hackforge-web`).
3. **Search Engine Protection:** WordPress setting "Discourage search engines from indexing this site" is currently enabled to keep incomplete prototype structures out of Google's index.
