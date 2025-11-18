# Pets Store Management System

A comprehensive Frappe application for managing a pets store with profit/cost tracking, inventory management, and professional reports.

## Features

### 📦 Inventory Management
- **Pet Product Master**: Manage all your pet products with detailed information
  - Product categories (Food, Toys, Accessories, Medicine, Grooming, etc.)
  - Product types (Dog, Cat, Bird, Fish, Reptile, Small Animal, General)
  - SKU and barcode tracking
  - Purchase and selling price management
  - Automatic profit margin calculation
  - Stock level tracking with automatic status updates
  - Reorder level alerts
  - Supplier information

### 💰 Sales Management
- **Sales Invoice**: Create and manage sales with automatic calculations
  - Customer information tracking
  - Multiple payment methods (Cash, Cards, Mobile Payment, Bank Transfer)
  - Automatic tax calculation
  - Real-time profit calculation
  - Automatic stock deduction on submission
  - Stock restoration on cancellation

### 🛒 Purchasing
- **Purchase Order**: Streamline your purchasing process
  - Supplier selection
  - Multiple items per order
  - Automatic total calculations
  - Stock receiving functionality
  - Order tracking (Draft, Submitted, Received, Cancelled)

- **Supplier Master**: Maintain supplier information
  - Contact details
  - Address information
  - Payment terms
  - Bank details

### 📊 Professional Reports
1. **Profit and Loss Report**
   - Revenue analysis
   - Cost tracking
   - Gross profit calculation
   - Profit margin percentage
   - Date-wise filtering

2. **Stock Level Report**
   - Current stock levels
   - Stock status (In Stock, Low Stock, Out of Stock)
   - Stock value calculation
   - Category-wise filtering

3. **Sales Analytics**
   - Product-wise sales analysis
   - Quantity sold tracking
   - Revenue and cost breakdown
   - Profit analysis
   - Visual charts for top products

### 🎨 Professional Workspace
- Quick access to all modules
- Real-time statistics
  - Open invoices count
  - Low stock items alert
  - Pending purchase orders
- Direct links to frequently used functions
- Organized by functional areas (Sales, Inventory, Purchasing, Reports)

## Installation

### Prerequisites
- Python 3.10+
- MariaDB or PostgreSQL
- Node.js 18+
- Redis

### Step 1: Install MariaDB (if not installed)
```bash
# macOS
brew install mariadb
brew services start mariadb

# Set root password
sudo mysql_secure_installation
```

### Step 2: Configure MariaDB for Frappe
```bash
mysql -u root -p
```

In MySQL prompt:
```sql
CREATE USER 'frappe'@'localhost' IDENTIFIED BY 'frappe123';
GRANT ALL PRIVILEGES ON *.* TO 'frappe'@'localhost' WITH GRANT OPTION;
FLUSH PRIVILEGES;
EXIT;
```

### Step 3: Create a new site
```bash
cd /Users/umartarek/Desktop/Conv/frappe-bench
bench new-site petsstore.local --admin-password admin123
```

### Step 4: Install the Pets Store app
```bash
bench --site petsstore.local install-app pets_store
```

### Step 5: Start the development server
```bash
bench start
```

### Step 6: Access the application
Open your browser and navigate to:
```
http://petsstore.local:8000
```

Login with:
- **Username**: Administrator
- **Password**: admin123

## Usage Guide

### 1. Setup Suppliers
1. Go to **Pets Store > Supplier**
2. Create new suppliers with their contact and payment details

### 2. Add Products
1. Go to **Pets Store > Pet Product**
2. Add your pet products with:
   - Product name and category
   - Purchase and selling prices
   - Initial stock quantity
   - Reorder level
   - Link to supplier

### 3. Create Purchase Orders
1. Go to **Pets Store > Purchase Order**
2. Select a supplier
3. Add products and quantities
4. Submit the order
5. Use "Receive Items" button to update stock

### 4. Process Sales
1. Go to **Pets Store > Sales Invoice**
2. Enter customer details
3. Add products to sell
4. System automatically calculates:
   - Subtotal
   - Tax
   - Total amount
   - Cost
   - Gross profit
5. Submit to finalize sale and reduce stock

### 5. View Reports
Access professional reports from the workspace:
- **Profit and Loss Report**: Track your profitability
- **Stock Level Report**: Monitor inventory levels
- **Sales Analytics**: Analyze sales performance

## Key Features

### Automatic Calculations
- ✅ Profit margin percentage
- ✅ Stock status updates
- ✅ Tax calculations
- ✅ Gross profit on sales
- ✅ Stock value computation

### Business Intelligence
- 📈 Sales trends and analytics
- 💹 Profit tracking
- 📊 Inventory valuation
- ⚠️ Low stock alerts

### Data Integrity
- 🔒 Submittable documents (cannot be edited after submission)
- ↩️ Cancellation with stock restoration
- 🔗 Linked documents for traceability
- 📝 Full audit trail with track changes

## Module Structure

```
pets_store/
├── inventory/          # Inventory management
│   └── Pet Product
├── sales/             # Sales management
│   ├── Sales Invoice
│   └── Sales Invoice Item
├── purchasing/        # Purchasing management
│   ├── Purchase Order
│   ├── Purchase Order Item
│   └── Supplier
└── reports/           # Professional reports
    ├── Profit and Loss Report
    ├── Stock Level Report
    └── Sales Analytics
```

## Customization

The app can be easily customized to add:
- Customer master with loyalty programs
- Product variants (sizes, colors)
- Multi-location inventory
- Discount schemes
- Payment tracking
- Delivery management
- And more!

## Support

For issues or questions, please check:
- Frappe Documentation: https://frappeframework.com/docs
- Frappe Forum: https://discuss.frappe.io

## License

MIT License

## Credits

Created with ❤️ using Frappe Framework
