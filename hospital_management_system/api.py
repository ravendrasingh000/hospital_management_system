import frappe

def create_prescription_prompt(doc, method):
    if doc.status == "Completed":
        frappe.msgprint(f"Create Prescription for {doc.patient}")
