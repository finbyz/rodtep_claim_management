import frappe
from frappe.custom.doctype.property_setter.property_setter import make_property_setter

VOUCHER_TYPES = ("RODTEP Entry", "Duty Drawback Entry")


def execute():
	add_voucher_types()


def add_voucher_types():
	"""Add the app's Journal Entry voucher types to the voucher_type select options."""
	meta = frappe.get_meta("Journal Entry")
	options = (meta.get_field("voucher_type").options or "").split("\n")
	missing = [v for v in VOUCHER_TYPES if v not in options]
	if not missing:
		return
	make_property_setter(
		"Journal Entry",
		"voucher_type",
		"options",
		"\n".join(options + missing),
		"Text",
		validate_fields_for_doctype=False,
	)
	frappe.clear_cache(doctype="Journal Entry")
