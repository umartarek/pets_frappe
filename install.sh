#!/bin/bash

# Pets Store - Quick Setup Script
# This script automates the MariaDB setup and site creation

set -e

echo "🐾 Pets Store - Quick Setup Script"
echo "===================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo -e "${RED}❌ This script is designed for macOS${NC}"
    exit 1
fi

# Step 1: Check/Install MariaDB
echo -e "${BLUE}Step 1: Checking MariaDB...${NC}"
if ! command -v mysql &> /dev/null; then
    echo "MariaDB not found. Installing..."
    brew install mariadb
    brew services start mariadb
    echo -e "${GREEN}✓ MariaDB installed and started${NC}"
else
    echo -e "${GREEN}✓ MariaDB already installed${NC}"
    # Make sure it's running
    brew services start mariadb 2>/dev/null || true
fi

# Step 2: Configure MariaDB
echo ""
echo -e "${BLUE}Step 2: Configuring MariaDB user...${NC}"
echo -e "${YELLOW}Please enter your MySQL root password (press Enter if none set yet):${NC}"

# Try to create the frappe user
mysql -u root -p << 'EOFMYSQL'
CREATE USER IF NOT EXISTS 'frappe'@'localhost' IDENTIFIED BY 'frappe123';
GRANT ALL PRIVILEGES ON *.* TO 'frappe'@'localhost' WITH GRANT OPTION;
FLUSH PRIVILEGES;
EOFMYSQL

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Database user configured${NC}"
else
    echo -e "${RED}❌ Failed to configure database user${NC}"
    echo "Please run: sudo mysql_secure_installation"
    exit 1
fi

# Step 3: Configure Frappe
echo ""
echo -e "${BLUE}Step 3: Configuring Frappe...${NC}"
cd /Users/umartarek/Desktop/Conv/frappe-bench

cat > sites/common_site_config.json << 'EOF'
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

echo -e "${GREEN}✓ Frappe configured${NC}"

# Step 4: Create site
echo ""
echo -e "${BLUE}Step 4: Creating site petsstore.local...${NC}"
bench new-site petsstore.local --admin-password admin123 --db-name pets_store_db

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Site created successfully${NC}"
else
    echo -e "${RED}❌ Failed to create site${NC}"
    exit 1
fi

# Step 5: Install app
echo ""
echo -e "${BLUE}Step 5: Installing Pets Store app...${NC}"
bench --site petsstore.local install-app pets_store

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ App installed successfully${NC}"
else
    echo -e "${RED}❌ Failed to install app${NC}"
    exit 1
fi

# Success message
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}🎉 Setup Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "To start the server, run:"
echo -e "${BLUE}  cd /Users/umartarek/Desktop/Conv/frappe-bench${NC}"
echo -e "${BLUE}  bench start${NC}"
echo ""
echo -e "Then open your browser to:"
echo -e "${BLUE}  http://petsstore.local:8000${NC}"
echo ""
echo -e "Login with:"
echo -e "  Username: ${YELLOW}Administrator${NC}"
echo -e "  Password: ${YELLOW}admin123${NC}"
echo ""
echo -e "Navigate to the ${YELLOW}Pets Store${NC} workspace to get started!"
echo ""
