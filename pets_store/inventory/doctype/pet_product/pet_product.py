# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class PetProduct(Document):
	def validate(self):
		self.calculate_profit_margin()
		self.update_stock_status()
	
	def calculate_profit_margin(self):
		"""Calculate profit margin percentage"""
		if self.purchase_price and self.selling_price:
			profit = self.selling_price - self.purchase_price
			self.profit_margin = (profit / self.purchase_price) * 100
	
	def update_stock_status(self):
		"""Update stock status based on current stock level"""
		if self.current_stock == 0:
			self.status = "Out of Stock"
		elif self.current_stock <= self.reorder_level:
			self.status = "Low Stock"
		else:
			self.status = "In Stock"
