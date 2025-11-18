# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data

def get_columns():
	return [
		{
			"fieldname": "invoice_date",
			"label": _("Date"),
			"fieldtype": "Date",
			"width": 100
		},
		{
			"fieldname": "invoice",
			"label": _("Invoice"),
			"fieldtype": "Link",
			"options": "Sales Invoice",
			"width": 150
		},
		{
			"fieldname": "customer_name",
			"label": _("Customer"),
			"fieldtype": "Data",
			"width": 150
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
			"fieldname": "gross_profit",
			"label": _("Gross Profit"),
			"fieldtype": "Currency",
			"width": 120
		},
		{
			"fieldname": "profit_margin",
			"label": _("Profit Margin %"),
			"fieldtype": "Percent",
			"width": 120
		}
	]

def get_data(filters):
	conditions = ""
	
	if filters.get("from_date"):
		conditions += " AND invoice_date >= %(from_date)s"
	
	if filters.get("to_date"):
		conditions += " AND invoice_date <= %(to_date)s"
	
	data = frappe.db.sql("""
		SELECT
			invoice_date,
			name as invoice,
			customer_name,
			total_amount as total_revenue,
			total_cost,
			gross_profit,
			CASE 
				WHEN total_amount > 0 
				THEN (gross_profit / total_amount) * 100 
				ELSE 0 
			END as profit_margin
		FROM
			`tabSales Invoice`
		WHERE
			docstatus = 1
			{conditions}
		ORDER BY
			invoice_date DESC
	""".format(conditions=conditions), filters, as_dict=1)
	
	return data
