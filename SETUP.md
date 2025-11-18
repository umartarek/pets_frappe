# Quick Setup Guide for Pets Store

## 🚀 Quick Start (5 minutes)

### Step 1: Install and Start MariaDB

```bash
# Install MariaDB
brew install mariadb

# Start MariaDB service
brew services start mariadb

# Secure the installation (set root password when prompted)
sudo mysql_secure_installation
```

When prompted:
- Set root password: **frappe123** (or your choice)
- Remove anonymous users: **Y**
- Disallow root login remotely: **Y**
- Remove test database: **Y**
- Reload privilege tables: **Y**

### Step 2: Configure Database User

```bash
# Login to MySQL
mysql -u root -p
# Enter the password you set above
```

Run these SQL commands:
```sql
CREATE USER 'frappe'@'localhost' IDENTIFIED BY 'frappe123';
GRANT ALL PRIVILEGES ON *.* TO 'frappe'@'localhost' WITH GRANT OPTION;
FLUSH PRIVILEGES;
EXIT;
```

### Step 3: Configure Frappe

Create/update the common_site_config.json:
```bash
cd /Users/umartarek/Desktop/Conv/frappe-bench/sites
cat > common_site_config.json << 'EOF'
{
 "db_host": "localhost",
 "db_port": 3306,
 "redis_cache": "redis://localhost:13000",
 "redis_queue": "redis://localhost:11000",
 "redis_socketio": "redis://localhost:12000",
 "root_password": "frappe123",
 "db_type": "mariadb"
}
EOF
```

### Step 4: Create Site

```bash
cd /Users/umartarek/Desktop/Conv/frappe-bench
bench new-site petsstore.local --admin-password admin123
```

### Step 5: Install App

```bash
bench --site petsstore.local install-app pets_store
```

### Step 6: Start Development Server

```bash
bench start
```

### Step 7: Access Application

1. Open browser to: `http://petsstore.local:8000`
2. Login with:
   - Username: **Administrator**
   - Password: **admin123**

3. Navigate to **Pets Store** workspace

## 🎯 What's Next?

### Initial Setup
1. **Add Suppliers** (at least 2-3)
2. **Add Products** (at least 10-15 products)
3. **Create a Purchase Order** to receive initial stock
4. **Process Sales** to test the system

### Try the Features
- ✅ Create a sales invoice and see profit calculation
- ✅ Check the Profit and Loss Report
- ✅ Review Stock Level Report
- ✅ Analyze Sales Analytics

## 📦 Sample Data (Optional)

Want to test quickly? Here's some sample data you can enter:

### Suppliers
1. **PetCo Wholesale**
   - Email: sales@petco.com
   - Phone: +1-555-0100

2. **Animal Kingdom Supplies**
   - Email: orders@animalkingdom.com
   - Phone: +1-555-0200

### Products
1. **Premium Dog Food 10kg** - Category: Food, Type: Dog
   - Purchase: $25, Selling: $45
   - Stock: 50, Reorder: 10

2. **Cat Litter 5L** - Category: Litter, Type: Cat
   - Purchase: $8, Selling: $15
   - Stock: 100, Reorder: 20

3. **Bird Cage Large** - Category: Cages, Type: Bird
   - Purchase: $40, Selling: $75
   - Stock: 15, Reorder: 5

## 🔧 Troubleshooting

### MariaDB won't start
```bash
brew services restart mariadb
# Check status
brew services list
```

### Can't connect to database
Check if MariaDB is running:
```bash
mysql -u root -p
```

### Port already in use
```bash
# Find what's using port 8000
lsof -i :8000
# Kill the process if needed
kill -9 <PID>
```

### Need to reset everything
```bash
bench --site petsstore.local drop-site
# Then repeat steps 4-6
```

## 📞 Need Help?

- Check the main README.md for detailed documentation
- Visit Frappe Forum: https://discuss.frappe.io
- Frappe Docs: https://frappeframework.com/docs

---

**🎉 You're all set! Enjoy managing your pets store!**
