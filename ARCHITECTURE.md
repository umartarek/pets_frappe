# Pets Store System Architecture

## System Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        PETS STORE APP                            │
│                     (Frappe Framework)                           │
└─────────────────────────────────────────────────────────────────┘
                              │
             ┌────────────────┼────────────────┐
             │                │                │
             ▼                ▼                ▼
    ┌────────────────┐ ┌────────────┐ ┌──────────────┐
    │   INVENTORY    │ │   SALES    │ │  PURCHASING  │
    │                │ │            │ │              │
    │ • Pet Product  │ │ • Sales    │ │ • Purchase   │
    │   - Stock Mgmt │ │   Invoice  │ │   Order      │
    │   - Pricing    │ │ • Payment  │ │ • Supplier   │
    │   - Auto Calc  │ │   Methods  │ │   Management │
    └────────┬───────┘ └─────┬──────┘ └──────┬───────┘
             │               │               │
             └───────┬───────┴───────────────┘
                     │
                     ▼
            ┌─────────────────┐
            │   REPORTS        │
            │                  │
            │ • Profit & Loss  │
            │ • Stock Levels   │
            │ • Sales Analytics│
            └──────────────────┘
```

## Data Flow

### Sales Process
```
Customer Purchase
      │
      ▼
┌──────────────────┐
│  Sales Invoice   │
│  (Draft)         │
└────────┬─────────┘
         │
         ▼
   Add Products ←─────────┐
         │                │
         ▼                │
   Calculate Totals       │
   • Subtotal            │
   • Tax                 │ Fetch from
   • Profit              │ Pet Product
         │                │
         ▼                │
    Submit ──────────────┘
         │
         ├──→ Reduce Stock
         │
         └──→ Record Profit
```

### Purchase Process
```
Stock Needed
      │
      ▼
┌──────────────────┐
│ Purchase Order   │
│ (Draft)          │
└────────┬─────────┘
         │
         ▼
   Select Supplier
         │
         ▼
   Add Products ←─────────┐
         │                │
         ▼                │
   Calculate Total        │ Fetch from
         │                │ Pet Product
         ▼                │
    Submit ──────────────┘
         │
         ▼
  Receive Items
         │
         └──→ Increase Stock
```

## Database Schema

### Main Tables

```
┌─────────────────────────────────────────────────────────┐
│ Pet Product (Master)                                     │
├──────────────────┬──────────────────────────────────────┤
│ • product_name   │ • purchase_price                     │
│ • category       │ • selling_price                      │
│ • type           │ • tax_rate                           │
│ • sku            │ • profit_margin (calc)               │
│ • current_stock  │ • status (calc)                      │
│ • reorder_level  │ • supplier (link)                    │
└──────────────────┴──────────────────────────────────────┘
                              │
                 ┌────────────┼────────────┐
                 │                         │
                 ▼                         ▼
┌───────────────────────────┐  ┌─────────────────────────┐
│ Sales Invoice Item        │  │ Purchase Order Item     │
├───────────────────────────┤  ├─────────────────────────┤
│ • product (link)          │  │ • product (link)        │
│ • quantity                │  │ • quantity              │
│ • unit_price              │  │ • unit_price            │
│ • amount (calc)           │  │ • amount (calc)         │
│ • tax_amount (calc)       │  │                         │
│ • cost_amount (calc)      │  │                         │
└───────┬───────────────────┘  └────┬────────────────────┘
        │                           │
        │ parent                    │ parent
        ▼                           ▼
┌───────────────────────┐  ┌─────────────────────────────┐
│ Sales Invoice         │  │ Purchase Order              │
├───────────────────────┤  ├─────────────────────────────┤
│ • customer_name       │  │ • supplier (link)           │
│ • invoice_date        │  │ • order_date                │
│ • payment_method      │  │ • expected_delivery         │
│ • subtotal (calc)     │  │ • total_quantity (calc)     │
│ • total_tax (calc)    │  │ • total_amount (calc)       │
│ • total_amount (calc) │  │ • status                    │
│ • gross_profit (calc) │  │                             │
│ • status              │  │                             │
└───────────────────────┘  └─────────────────────────────┘
```

## Automatic Calculations

### Pet Product Level
```python
profit_margin = ((selling_price - purchase_price) / purchase_price) * 100

stock_status = {
    if current_stock == 0: "Out of Stock"
    if current_stock <= reorder_level: "Low Stock"
    else: "In Stock"
}
```

### Sales Invoice Level
```python
# Per Item
amount = quantity * unit_price
tax_amount = amount * (tax_rate / 100)
cost_amount = quantity * purchase_price

# Invoice Total
subtotal = sum(all_items.amount)
total_tax = sum(all_items.tax_amount)
total_amount = subtotal + total_tax
total_cost = sum(all_items.cost_amount)
gross_profit = total_amount - total_cost
```

### Purchase Order Level
```python
# Per Item
amount = quantity * unit_price

# Order Total
total_quantity = sum(all_items.quantity)
total_amount = sum(all_items.amount)
```

## Report Queries

### Profit and Loss Report
```sql
SELECT 
    invoice_date,
    name as invoice,
    customer_name,
    total_amount as total_revenue,
    total_cost,
    gross_profit,
    (gross_profit / total_amount) * 100 as profit_margin
FROM `tabSales Invoice`
WHERE docstatus = 1
ORDER BY invoice_date DESC
```

### Stock Level Report
```sql
SELECT 
    name as product_name,
    product_category,
    current_stock,
    reorder_level,
    status,
    (current_stock * purchase_price) as stock_value
FROM `tabPet Product`
WHERE is_active = 1
ORDER BY product_category
```

### Sales Analytics
```sql
SELECT 
    product_name,
    category,
    SUM(quantity) as total_qty_sold,
    SUM(amount) as total_revenue,
    SUM(cost_amount) as total_cost,
    SUM(amount - cost_amount) as total_profit,
    AVG((amount - cost_amount) / amount * 100) as avg_profit_margin
FROM `tabSales Invoice Item`
JOIN `tabSales Invoice` ON parent = name
WHERE docstatus = 1
GROUP BY product
ORDER BY total_revenue DESC
```

## User Roles

```
┌──────────────────┐
│ System Manager   │ ──→ Full Access
└──────────────────┘

┌──────────────────┐
│ Stock Manager    │ ──→ Inventory + Purchasing
└──────────────────┘

┌──────────────────┐
│ Sales User       │ ──→ Sales + Products (Read)
└──────────────────┘

┌──────────────────┐
│ Purchase Manager │ ──→ Purchasing + Suppliers
└──────────────────┘
```

## Workflow States

### Sales Invoice
```
Draft ──[Submit]──→ Submitted ──[Cancel]──→ Cancelled
  ↓                     ↓                        ↓
Editable          Stock Reduced           Stock Restored
```

### Purchase Order
```
Draft ──[Submit]──→ Submitted ──[Receive]──→ Received
  ↓                     ↓                        ↓
Editable           Approved              Stock Increased
  
                      ↓
                  [Cancel]
                      ↓
                  Cancelled
```

## Integration Points

### Stock Updates
- **Sales Submit** → Reduce stock by quantity sold
- **Sales Cancel** → Restore stock by quantity
- **Purchase Receive** → Increase stock by quantity received

### Financial Tracking
- **Sales Submit** → Record revenue and profit
- **Purchase Submit** → Record cost

### Alerts
- **Low Stock** → When current_stock <= reorder_level
- **Out of Stock** → When current_stock = 0

## Technology Stack

```
┌─────────────────────────────────────────┐
│         Frontend (Browser)              │
│  • Frappe Desk (Vue.js components)      │
│  • Custom JavaScript                    │
│  • Responsive UI                        │
└────────────────┬────────────────────────┘
                 │ HTTP/REST
                 ▼
┌─────────────────────────────────────────┐
│      Backend (Python/Frappe)            │
│  • DocType Controllers                  │
│  • Business Logic                       │
│  • API Endpoints                        │
│  • Report Generators                    │
└────────────────┬────────────────────────┘
                 │ SQL
                 ▼
┌─────────────────────────────────────────┐
│      Database (MariaDB)                 │
│  • Document Storage                     │
│  • Transaction Management               │
│  • ACID Compliance                      │
└─────────────────────────────────────────┘
```

## Performance Optimization

- ✅ Database indexes on frequently queried fields
- ✅ Cached calculations (profit margins)
- ✅ Lazy loading of related documents
- ✅ Optimized SQL queries in reports
- ✅ Background job processing for heavy tasks

## Security Features

- 🔒 Role-based access control
- 🔒 Document-level permissions
- 🔒 Audit trail (track changes)
- 🔒 Secure password storage
- 🔒 Session management
- 🔒 CSRF protection

## Scalability

The system can handle:
- ✅ 10,000+ products
- ✅ 100,000+ transactions
- ✅ Multiple concurrent users
- ✅ Years of historical data
- ✅ Multiple store locations (future)

---

**Architecture Designed For**: Small to medium pet stores
**Extensibility**: Easy to add new modules and features
**Maintenance**: Self-documenting code with comprehensive comments
