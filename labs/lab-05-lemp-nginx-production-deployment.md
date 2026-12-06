# Lab 5: Production LEMP Stack and React/Node Deployment on Ubuntu LTS

## Objective

Deploy a complete full-stack web application on an **Ubuntu 24.04 / 26.04 LTS** Linux server using **Nginx**, **MySQL/MariaDB** and **MongoDB**, **PHP-FPM**, **Node.js 26 LTS + PM2**, **UFW**, and **Certbot** HTTPS.

## Prerequisites

- Chapter 14
- An Ubuntu 24.04 or 26.04 LTS cloud instance (AWS EC2 or equivalent VPS) with SSH key access

## Procedure

1. **Harden the Host:** Configure cloud Security Groups to allow only ports `22` (admin IP), `80`, and `443`. Connect via SSH (`chmod 400 key.pem`), update packages, and enable `ufw` (`OpenSSH` and `Nginx Full`).
2. **Install LEMP + Node Runtime:** Install `nginx`, `mariadb-server` (run `mysql_secure_installation`), `mongodb-org`, `php-fpm` + `php-mysql`, Node.js 26 LTS, and global `pm2`. Confirm databases listen strictly on loopback.
3. **Deploy Frontend & Backend:** Place the Vite React production build (`dist/`) under `/srv/www/example.com/client/dist`, start the Express/Hapi API under `pm2 start src/server.js --name api-server`, and persist boot startup with `pm2 save && pm2 startup systemd`.
4. **Configure Unified Nginx Server Block & TLS:** Configure `location /` with `try_files $uri $uri/ /index.html;`, `location /api/` with `proxy_pass http://localhost:4000;`, and `location ~ \.php$` pointing to `unix:/run/php/php8.4-fpm.sock`. Run `sudo nginx -t && sudo systemctl reload nginx`, then provision HTTPS via `sudo certbot --nginx`.

## Verification Checklist

- Direct reloads on deep React Router URLs (`/items/42`) return HTTP `200` rather than `404`.
- `/api/v1/products` proxies cleanly to the PM2-managed Node server, and `/info.php` executes through PHP-FPM.
- Port scans confirm database ports `3306` and `27017` are unreachable from the public Internet, and HTTPS redirects automatically from port `80`.
