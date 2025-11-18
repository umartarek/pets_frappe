# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data)
	return columns, data, None, chart

def get_columns():
	return [
		{
			"fieldname": "product_name",
			"label": _("Product"),
			"fieldtype": "Data",
			"width": 200
		},
		{
			"fieldname": "category",
			"label": _("Category"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "total_qty_sold",
			"label": _("Quantity Sold"),
			"fieldtype": "Float",
			"width": 120
		},
		{
			"fieldname": "total_revenue",
			"label": _("Revenue"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "total_cost",
			"label": _("Cost"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "total_profit",
			"label": _("Profit"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "avg_profit_margin",
			"label": _("Avg Profit %"),
			"fieldtype": "Percent",
			"width": 100
		}
	]

def get_data(filters):
	conditions = ""
	
	if filters.get("from_date"):
		conditions += " AND si.invoice_date >= %(from_date)s"
	
	if filters.get("to_date"):
		conditions += " AND si.invoice_date <= %(to_date)s"
	
	if filters.get("category"):
		conditions += " AND pp.product_category = %(category)s"
	
	data = frappe.db.sql("""
		SELECT
			sii.product_name,
			pp.product_category as category,
			SUM(sii.quantity) as total_qty_sold,
			SUM(sii.amount) as total_revenue,
			SUM(sii.cost_amount) as total_cost,
			SUM(sii.amount - sii.cost_amount) as total_profit,
			AVG((sii.amount - sii.cost_amount) / NULLIF(sii.amount, 0) * 100) as avg_profit_margin
		FROM
			`tabSales Invoice Item` sii
		INNER JOIN
			`tabSales Invoice` si ON si.name = sii.parent
		INNER JOIN
			`tabPet Product` pp ON pp.name = sii.product
		WHERE
			si.docstatus = 1
			{conditions}
		GROUP BY
			sii.product
		ORDER BY
			total_revenue DESC
	""".format(conditions=conditions), filters, as_dict=1)
	
	return data

def get_chart_data(data):
	if not data:
		return None
	
	labels = [d.product_name[:20] for d in data[:10]]  # Top 10 products
	revenues = [d.total_revenue for d in data[:10]]
	
	return {
		"data": {
			"labels": labels,
			"datasets": [
				{
					"name": "Revenue",
					"values": revenues
				}
			]
		},
		"type": "bar",
		"colors": ["#7cd6fd"]
	}
