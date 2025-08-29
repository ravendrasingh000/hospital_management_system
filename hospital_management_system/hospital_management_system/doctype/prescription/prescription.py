# Copyright (c) 2025, Ravendra singh and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document

class Prescription(Document):
    def validate(self):
        if not self.medicines:
            frappe.throw("Please add at least one medicine.")

    def before_insert(self):
        # Auto fetch from appointments
        if self.appointments:
            appointments = frappe.get_doc("Appointments", self.appointments)
            self.patient = appointments.patient
            self.doctor = appointments.doctor
