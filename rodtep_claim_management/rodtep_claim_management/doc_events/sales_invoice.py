import frappe
from frappe.utils import flt


def validate(self, method):
	calc(self)


def calc(self):
	self.freight = sum(flt(row.get("freight")) for row in self.items)
	self.insurance = sum(flt(row.get("insurance")) for row in self.items)
	self.total_duty_drawback = sum(flt(row.get("duty_drawback_amount")) for row in self.items)
	self.total_fob_value = sum(flt(row.get("fob_value_inr")) for row in self.items)
	self.total_meis = sum(flt(row.get("meis_value")) for row in self.items)
