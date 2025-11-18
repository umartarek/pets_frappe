# Copyright (c) 2025, Pets Store and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class SalesInvoice(Document):
	def validate(self):
		self.calculate_totals()
	
	def calculate_totals(self):
		"""Calculate subtotal, taxes, total amount, cost, and profit"""
		self.subtotal = 0
		self.total_tax = 0
		self.total_cost = 0
		
		for item in self.items:
			self.subtotal += item.amount
			self.total_tax += item.tax_amount
			self.total_cost += item.cost_amount
		
		self.total_amount = self.subtotal + self.total_tax
		self.gross_profit = self.total_amount - self.total_cost
	
	def on_submit(self):
		"""Update stock when invoice is submitted"""
		self.update_stock()
		self.status = "Submitted"
	
	def update_stock(self):
		"""Reduce stock quantity for sold items"""
		for item in self.items:
			product = frappe.get_doc("Pet Product", item.product)
			product.current_stock -= item.quantity
			product.save()
	
	def on_cancel(self):
		"""Restore stock when invoice is cancelled"""
		self.restore_stock()
		self.status = "Cancelled"
	
	def restore_stock(self):
		"""Add back stock quantity for cancelled items"""
		for item in self.items:
			product = frappe.get_doc("Pet Product", item.product)
			product.current_stock += item.quantity
			product.save()
