# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class PurchaseOrderItem(Document):
	def validate(self):
		self.calculate_amount()
	
	def calculate_amount(self):
		"""Calculate line total"""
		self.amount = self.quantity * self.unit_price
