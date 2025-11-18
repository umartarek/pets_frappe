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
			"fieldname": "product_name",
			"label": _("Product"),
			"fieldtype": "Link",
			"options": "Pet Product",
			"width": 200
		},
		{
			"fieldname": "product_category",
			"label": _("Category"),
			"fieldtype": "Data",
			"width": 120
		},
		{
			"fieldname": "current_stock",
			"label": _("Current Stock"),
			"fieldtype": "Float",
			"width": 120
		},
		{
			"fieldname": "reorder_level",
			"label": _("Reorder Level"),
			"fieldtype": "Float",
			"width": 120
		},
		{
			"fieldname": "unit_of_measure",
			"label": _("UOM"),
			"fieldtype": "Data",
			"width": 80
		},
		{
			"fieldname": "status",
			"label": _("Status"),
			"fieldtype": "Data",
			"width": 100
		},
		{
			"fieldname": "stock_value",
			"label": _("Stock Value"),
			"fieldtype": "Currency",
			"width": 120
		}
	]

def get_data(filters):
	conditions = ""
	
	if filters.get("product_category"):
		conditions += " AND product_category = %(product_category)s"
	
	if filters.get("status"):
		conditions += " AND status = %(status)s"
	
	data = frappe.db.sql("""
		SELECT
			name as product_name,
			product_category,
			current_stock,
			reorder_level,
			unit_of_measure,
			status,
			(current_stock * purchase_price) as stock_value
		FROM
			`tabPet Product`
		WHERE
			is_active = 1
			{conditions}
		ORDER BY
			product_category, product_name
	""".format(conditions=conditions), filters, as_dict=1)
	
	return data
