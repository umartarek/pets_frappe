# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class PurchaseOrder(Document):
	def validate(self):
		self.calculate_totals()
	
	def calculate_totals(self):
		"""Calculate total quantity and amount"""
		self.total_quantity = 0
		self.total_amount = 0
		
		for item in self.items:
			self.total_quantity += item.quantity
			self.total_amount += item.amount
	
	def on_submit(self):
		"""Update status when submitted"""
		self.status = "Submitted"
	
	def receive_items(self):
		"""Receive items and update stock"""
		for item in self.items:
			product = frappe.get_doc("Pet Product", item.product)
			product.current_stock += item.quantity
			product.save()
		
		self.status = "Received"
		self.save()
		
		frappe.msgprint("Stock updated successfully")
	
	def on_cancel(self):
		"""Update status when cancelled"""
		self.status = "Cancelled"
