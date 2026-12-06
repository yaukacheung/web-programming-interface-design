# Week 15 Lab: Production LEMP Stack, Nginx Reverse Proxy, PHP-FPM & PM2

**Aligned Chapter:** [Chapter 14: Production Server Hosting: LEMP Stack, Nginx Reverse Proxy, PHP-FPM, and Cloud Deployment](../../chapters/14-production-hosting-lemp-nginx-cloud.md)  
**Companion Lecture Slides:** [Week 15 Lecture Slides (PPTX)](../lectures/Week_15_Lecture.pptx)  
**Companion Lab Slides:** [Week 15 Lab Slides (PPTX)](Week_15_Lab.pptx)

## Learning Objectives

- Provision and harden an **Ubuntu 24.04 / 26.04 LTS** Linux server on **AWS EC2** with SSH key authentication and UFW firewall rules.
- Install and configure the **LEMP stack**: **Linux** (Ubuntu LTS), **Nginx** ("Engine-X"), **MySQL 8.4 / MariaDB 11.8** (or **MongoDB 8/9**), and **PHP 8.4/8.5 with PHP-FPM**.
- Deploy a production **React** Vite build behind **Nginx** with SPA fallback routing (`try_files $uri /index.html`) and reverse-proxy `/api/` traffic to **Express.js 5 / Hapi.js 21** managed by **PM2**.
- Automate free TLS certificates with **Certbot (Let's Encrypt)** and establish logging, process supervision, and database backup routines.

## Architecture Overview

1. **AWS EC2 + TLS:** UFW 22/80/443 | Certbot Auto-TLS | Zero Public DB
2. **Nginx Proxy:** / -> React dist/ | /api -> PM2 :4000 | *.php -> FPM sock
3. **Data & Ops:** MySQL/MariaDB | MongoDB 127.0.0.1 | PM2 + Backups

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-15` project folder and run the verification baseline:

```bash
mkdir -p week-15/src && cd week-15
sudo nginx -t && sudo systemctl reload nginx
pm2 start src/server.js --name api-server && pm2 save && sudo certbot --nginx
```

### Task 2: Core Implementation
Implement the primary exercise for **Production LEMP Stack, Nginx Reverse Proxy, PHP-FPM & PM2** using the worked patterns in Chapter 14: Production Server Hosting: LEMP Stack, Nginx Reverse Proxy, PHP-FPM, and Cloud Deployment (reference starter code in Slide 6–8 of `Week_15_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
