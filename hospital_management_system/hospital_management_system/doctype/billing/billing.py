# Copyright (c) 2025, Ravendra singh and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document

class Billing(Document):
    def validate(self):
        self.total_amount = (self.doctor_fee or 0) + (self.medicine_charges or 0) + (self.other_charges or 0)

    def before_insert(self):
        if self.appointment:
            # Doctor from Appointment doctype
            appointment = frappe.get_doc("Appointments", self.appointment)
            doctor_id = appointment.doctor

            # Consultation Fee from doctor doctype
            doctor = frappe.get_doc("Doctor", doctor_id)
            self.doctor_fee = doctor.consultation_fee or 0
