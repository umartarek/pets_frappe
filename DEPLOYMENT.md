# 🚀 Server Deployment Guide - Pets Store App

## Prerequisites

Your server should have:
- **Python** 3.10 or higher
- **Node.js** 18 or higher
- **MariaDB** 10.6+ or **MySQL** 8.0+
- **Redis** 6.0+
- **Frappe Bench** installed

---

## Installation Methods

### Method 1: Install from Git Repository (Recommended)

#### Step 1: SSH into your server
```bash
ssh user@your-server.com
```

#### Step 2: Navigate to your Frappe bench
```bash
cd /path/to/frappe-bench
```

#### Step 3: Get the app from Git
```bash
# If you've pushed to GitHub/GitLab
bench get-app https://github.com/yourusername/pets_store.git

# Or if installing from local path
bench get-app /path/to/pets_store
```

#### Step 4: Install on a site
```bash
bench --site your-site.com install-app pets_store
```

#### Step 5: Restart bench
```bash
bench restart
```

---

### Method 2: Install from Package (setup.py)

#### Step 1: Upload the app to server
```bash
# From your local machine, upload via SCP
scp -r /Users/umartarek/Desktop/Conv/frappe-bench/apps/pets_store user@server:/tmp/

# Or use rsync
rsync -avz /Users/umartarek/Desktop/Conv/frappe-bench/apps/pets_store/ user@server:/tmp/pets_store/
```

#### Step 2: SSH into server
```bash
ssh user@your-server.com
```

#### Step 3: Move to bench apps directory
```bash
cd /path/to/frappe-bench/apps
mv /tmp/pets_store ./
```

#### Step 4: Install the app using setup.py
```bash
cd /path/to/frappe-bench
./env/bin/pip install -e ./apps/pets_store
```

#### Step 5: Add to bench apps.txt
```bash
echo "pets_store" >> sites/apps.txt
```

#### Step 6: Install on site
```bash
bench --site your-site.com install-app pets_store
```

#### Step 7: Build assets
```bash
bench build --app pets_store
```

#### Step 8: Restart
```bash
bench restart
```

---

### Method 3: Production Deployment with Bench

#### Complete Production Setup

```bash
# 1. Get the app
cd /path/to/frappe-bench
bench get-app /path/to/pets_store

# 2. Create a new production site (if needed)
bench new-site mystore.yourdomain.com --admin-password [secure-password]

# 3. Install the app
bench --site mystore.yourdomain.com install-app pets_store

# 4. Enable site for production
bench --site mystore.yourdomain.com enable-scheduler

# 5. Setup production config
sudo bench setup production [your-user]

# 6. Setup SSL (if using Let's Encrypt)
sudo bench setup lets-encrypt mystore.yourdomain.com

# 7. Restart all services
sudo service nginx reload
sudo supervisorctl restart all
```

---

## Environment-Specific Configurations

### Development Server
```bash
cd /path/to/frappe-bench
bench start
```

### Production Server
```bash
# Uses supervisor and nginx
sudo supervisorctl restart all
sudo service nginx reload
```

---

## Database Migration

After installation, run migrations:

```bash
bench --site your-site.com migrate
bench --site your-site.com clear-cache
bench --site your-site.com build
```

---

## Verification

### Check if app is installed:
```bash
bench --site your-site.com list-apps
```

You should see:
```
frappe
pets_store
```

### Access the app:
```
https://your-site.com
```

Login and navigate to **Pets Store** workspace.

---

## Troubleshooting

### App not showing up
```bash
bench --site your-site.com install-app pets_store --force
bench --site your-site.com migrate
bench build --app pets_store
bench restart
```

### Permission errors
```bash
sudo chown -R [your-user]:[your-user] /path/to/frappe-bench
```

### Build errors
```bash
bench build --app pets_store --force
```

### Clear everything and rebuild
```bash
bench --site your-site.com clear-cache
bench --site your-site.com clear-website-cache  
bench build --app pets_store
bench restart
```

---

## Updating the App

When you make changes:

```bash
cd /path/to/frappe-bench/apps/pets_store
git pull origin main  # If using git

# Then migrate
bench --site your-site.com migrate
bench build --app pets_store
bench restart
```

---

## Uninstalling

```bash
# Uninstall from site
bench --site your-site.com uninstall-app pets_store

# Remove app from bench
bench remove-app pets_store
```

---

## Performance Optimization

### Enable caching
```bash
bench --site your-site.com set-config enable_cache 1
```

### Setup background workers
```bash
bench setup supervisor
sudo supervisorctl restart all
```

---

## Backup Before Deployment

Always backup before installing:

```bash
# Backup files and database
bench --site your-site.com backup --with-files

# Backups are stored in
ls -lh sites/your-site.com/private/backups/
```

---

## Server Requirements

### Minimum Requirements
- **CPU:** 2 cores
- **RAM:** 4 GB
- **Storage:** 20 GB
- **Bandwidth:** 100 Mbps

### Recommended for Production
- **CPU:** 4+ cores
- **RAM:** 8+ GB
- **Storage:** 50+ GB SSD
- **Bandwidth:** 1 Gbps

---

## Security Checklist

- [ ] Change default admin password
- [ ] Setup SSL certificate
- [ ] Configure firewall
- [ ] Setup regular backups
- [ ] Enable fail2ban
- [ ] Restrict database access
- [ ] Setup monitoring

---

## Support

For issues:
1. Check logs: `bench --site your-site.com console`
2. Review error logs: `tail -f logs/worker.error.log`
3. Check supervisor status: `sudo supervisorctl status`

---

**Ready to deploy!** 🚀

The app is now ready to be installed on any Frappe server using the methods above.
