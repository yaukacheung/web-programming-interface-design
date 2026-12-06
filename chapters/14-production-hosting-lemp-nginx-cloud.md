# Chapter 14: Production Server Hosting: LEMP Stack, Nginx Reverse Proxy, PHP-FPM, and Cloud Deployment

## Learning Objectives

- Provision and harden an **Ubuntu 24.04 / 26.04 LTS** Linux server on **AWS EC2** with SSH key authentication and UFW firewall rules.
- Install and configure the **LEMP stack**: **Linux** (Ubuntu LTS), **Nginx** ("Engine-X"), **MySQL 8.4 / MariaDB 11.8** (or **MongoDB 8/9**), and **PHP 8.4/8.5 with PHP-FPM**.
- Deploy a production **React** Vite build behind **Nginx** with SPA fallback routing (`try_files $uri /index.html`) and reverse-proxy `/api/` traffic to **Express.js 5 / Hapi.js 21** managed by **PM2**.
- Automate free TLS certificates with **Certbot (Let's Encrypt)** and establish logging, process supervision, and database backup routines.

## 14.1 Cloud Provisioning and Linux Server Hardening

Hosting a web application in production begins with provisioning a virtual machine (such as an **AWS EC2** instance running **Ubuntu Server 24.04 LTS** or **26.04 LTS**). Configure the cloud **Security Group** with least-privilege inbound rules:

| Port | Protocol | Source | Purpose |
|---|---|---|---|
| `22` | TCP | Admin IP only | SSH key-based administration (`chmod 400 key.pem`) |
| `80` | TCP | `0.0.0.0/0` | HTTP (redirected to HTTPS + Certbot ACME challenge) |
| `443` | TCP | `0.0.0.0/0` | Production HTTPS (TLS 1.3) |
| `3306` / `27017` | — | **Blocked publicly** | MySQL/MariaDB and MongoDB bound strictly to localhost |

After connecting via SSH (`ssh -i key.pem ubuntu@<public-ip>`), update packages and enable the host firewall:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y nginx ufw gnupg curl
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

![Figure 14.1: Production LEMP + Node.js/React Hosting on Ubuntu LTS](../diagrams/charts/fig-14-01-lemp-nginx-reverse-proxy-architecture.svg)

*Figure 14.1: Production LEMP + Node.js/React Hosting on Ubuntu LTS*

## 14.2 Installing the LEMP Stack (Nginx, Database, and PHP-FPM)

Unlike Apache's traditional embedded module model, **Nginx** uses an asynchronous, event-driven architecture that serves static assets directly at high concurrency while delegating dynamic PHP requests over a local Unix domain socket to **PHP-FPM** (FastCGI Process Manager) and Node.js API requests over HTTP `proxy_pass`.

### 14.2.1 Databases: MySQL / MariaDB and MongoDB

Choose the relational and/or document database engines required by your application, and keep both bound to loopback:

```bash
# Option A: Relational SQL (MariaDB 11.8 / MySQL 8.4)
sudo apt install -y mariadb-server
sudo mysql_secure_installation

# Option B: Document NoSQL (MongoDB 8.0 Community on Ubuntu LTS)
curl -fsSL https://www.mongodb.org/static/pgp/server-8.0.asc | \
  sudo gpg -o /usr/share/keyrings/mongodb-server-8.0.gpg --dearmor
echo "deb [ arch=amd64,arm64 signed-by=/usr/share/keyrings/mongodb-server-8.0.gpg ] https://repo.mongodb.org/apt/ubuntu $(lsb_release -sc)/mongodb-org/8.0 multiverse" | \
  sudo tee /etc/apt/sources.list.d/mongodb-org-8.0.list
sudo apt update && sudo apt install -y mongodb-org
sudo systemctl enable --now mongod
```

### 14.2.2 PHP-FPM and Node.js 26 LTS with PM2

```bash
# Install PHP 8.4/8.5 with PHP-FPM and database drivers
sudo apt install -y php-fpm php-cli php-mysql php-curl php-mbstring php-xml php-zip
sudo systemctl status php*-fpm

# Install Node.js 26 LTS and PM2 process manager
curl -fsSL https://deb.nodesource.com/setup_26.x | sudo -E bash -
sudo apt install -y nodejs
sudo npm install -g pm2
```

## 14.3 Unified Nginx Server Block: React SPA + Node API + PHP-FPM

Place production web roots under `/srv/www/example.com` and configure `/etc/nginx/sites-available/example.com`:

```nginx
server {
    listen 80;
    server_name example.com www.example.com;

    root /srv/www/example.com/client/dist;
    index index.html index.php;

    # 1. React SPA static build with client-side router fallback
    location / {
        try_files $uri $uri/ /index.html;
    }

    # 2. Reverse proxy to Express.js 5 / Hapi.js 21 managed by PM2
    location /api/ {
        proxy_pass http://localhost:4000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }

    # 3. PHP-FPM FastCGI handler over Unix socket
    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.4-fpm.sock;
    }

    location ~ /\.ht {
        deny all;
    }

    access_log /var/log/nginx/example.access.log;
    error_log  /var/log/nginx/example.error.log;
}
```

Enable the site, verify syntax, start the Node.js API under PM2, and provision HTTPS via **Certbot**:

```bash
sudo ln -s /etc/nginx/sites-available/example.com /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx

cd /srv/www/example.com/server
pm2 start src/server.js --name api-server
pm2 save && pm2 startup systemd

sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/bin/certbot
sudo certbot --nginx -d example.com -d www.example.com
```

## 14.4 Hybrid LEMP + Node.js Troubleshooting and Observability

When deploying a unified Nginx reverse proxy serving a React SPA, a PM2-managed Node.js API, and optional PHP-FPM endpoints on the same Ubuntu LTS host, diagnose production faults systematically:

| HTTP Symptom | Most Likely Cause | Diagnostic Command |
|---|---|---|
| `502 Bad Gateway` on `/api/` | Express/Hapi crashed or listening on wrong port | `pm2 status && pm2 logs api-server --lines 40` |
| `502 Bad Gateway` on `*.php` | PHP-FPM service stopped or mismatched socket version | `ls -la /run/php/ && sudo systemctl status php*-fpm` |
| `404 Not Found` on React route refresh | Missing SPA fallback in `location /` | Verify `try_files $uri $uri/ /index.html;` + `sudo nginx -t` |
| `403 Forbidden` on static assets | Incorrect `/srv/www` directory permissions | `namei -l /srv/www/example.com/client/dist/index.html` |
| TLS certificate expiry warning | Certbot systemd timer inactive or port 80 blocked | `sudo certbot renew --dry-run && sudo ufw status` |

### 14.4.1 Zero-Downtime Deployments and Automated Backups

Automate releases with a repeatable deployment script (`git pull`, `npm ci`, `npm run build`, `pm2 reload api-server`) and schedule nightly cron jobs that compress `mysqldump` or `mongodump` archives to encrypted off-host object storage (such as AWS S3) while verifying restore drills periodically.

![Figure 14.2: LEMP Fault Triage, Zero-Downtime Reload & Backup Pipeline](../diagrams/charts/fig-14-02-lemp-troubleshooting-zero-downtime-backups.svg)

*Figure 14.2: LEMP Fault Triage, Zero-Downtime Reload & Backup Pipeline*

Figure 14.2 provides an operational runbook for running hybrid LEMP + Node.js/React servers reliably after initial launch. The left panel maps the four most common production HTTP errors (`502`, `404`, `403`, TLS warnings) directly to their diagnostic commands, while the right panel shows the zero-downtime deployment sequence (`pm2 reload`, `nginx -t`, `systemctl reload nginx`) paired with automated nightly `mysqldump` / `mongodump` off-host backups.

## Review Questions

1. Why does Nginx with PHP-FPM handle higher concurrent connections than legacy prefork web servers?
2. What breaks in a React Router SPA if Nginx uses `try_files $uri $uri/ =404;` instead of `try_files $uri $uri/ /index.html;`?
3. Why should database ports (`3306` and `27017`) never be opened to `0.0.0.0/0` in an AWS EC2 Security Group?
4. Explain what `pm2 save` and `pm2 startup systemd` accomplish for a Node.js Express or Hapi API after a server reboot.
5. How does Certbot automate both initial TLS certificate issuance and ongoing 90-day renewals for Nginx?
