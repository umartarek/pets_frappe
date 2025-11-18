# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def get_data():
	return {
		'fieldname': 'product',
		'transactions': [
			{
				'label': _('Sales'),
				'items': ['Sales Invoice']
			},
			{
				'label': _('Purchasing'),
				'items': ['Purchase Order']
			}
		]
	}
