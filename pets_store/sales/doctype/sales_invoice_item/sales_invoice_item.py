# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class SalesInvoiceItem(Document):
	def validate(self):
		self.calculate_amount()
		self.calculate_tax()
		self.calculate_cost()
	
	def calculate_amount(self):
		"""Calculate line total"""
		self.amount = self.quantity * self.unit_price
	
	def calculate_tax(self):
		"""Calculate tax amount"""
		if self.tax_rate:
			self.tax_amount = self.amount * (self.tax_rate / 100)
		else:
			self.tax_amount = 0
	
	def calculate_cost(self):
		"""Calculate total cost for this line"""
		self.cost_amount = self.quantity * self.purchase_price
