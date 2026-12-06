# Appendix A: Developer Toolchain and LEMP Production Cheatsheet

## A.1 Recommended 2026 Local Toolchain

| Tool | Recommended Version | Verification Command |
|---|---|---|
| Node.js | `26.x` Active LTS ("Lithium") | `node -v && npm -v` |
| Vite + React | Vite `8.x`, React `19.3.x` | `npm create vite@latest` |
| Express.js | `5.x` | `npm install express@5` |
| Hapi.js + Joi | `@hapi/hapi@21`, `joi`, `@hapi/boom` | `npm install @hapi/hapi joi @hapi/boom` |
| MySQL / MariaDB | MySQL `8.4 LTS` or MariaDB `11.8` + `mysql2` | `mysql --version` |
| MongoDB + Mongoose | MongoDB `8.0/9.0` + `mongoose@9` | `mongosh --version` |
| Ubuntu Server | Ubuntu `24.04 LTS` or `26.04 LTS` | `lsb_release -a` |

## A.2 LEMP + Node.js Operations Cheatsheet

```bash
# Test and reload Nginx after modifying /etc/nginx/sites-available/
sudo nginx -t && sudo systemctl reload nginx

# Inspect PHP-FPM socket and service status
ls -la /run/php/
sudo systemctl status php*-fpm

# Manage Node.js APIs with PM2
pm2 start src/server.js --name api-server
pm2 logs api-server --lines 50
pm2 restart api-server
pm2 save && pm2 startup systemd

# Database local backups (MySQL/MariaDB and MongoDB)
mysqldump -u app_user -p app_db | gzip > backup_mysql_$(date +%F).sql.gz
mongodump --uri="mongodb://localhost:27017/app_db" --archive=backup_mongo_$(date +%F).gz --gzip

# Verify Certbot TLS auto-renewal timer
sudo certbot renew --dry-run
```
