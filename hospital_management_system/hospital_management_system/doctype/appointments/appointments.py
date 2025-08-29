# Copyright (c) 2025, Ravendra singh and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Appointments(Document):
    def validate(self):
        #Double booking 
        exists = frappe.db.exists(
            "Appointments",
            {
                "doctor": self.doctor,
                "appointments_date": self.appointments_date,
                "time_slot": self.time_slot,
                "name": ["!=", self.name]
            }
        )
        if exists:
            frappe.throw("This slot is already booked for the selected doctor.")

        #Daily slot limit check
        count = frappe.db.count(
            "Appointments",
            {
                "doctor": self.doctor,
                "appointments_date": self.appointments_date,
                "status": "Scheduled"
            }
        )
        doctor_slots = frappe.db.get_value("Doctor", self.doctor, "available_slots_per_day")
        if count >= doctor_slots:
            frappe.throw("This doctor has reached the maximum appointments for today.")



# ......................................Email Send..................................................


    def on_update(self):
        # Patient ki email & name fetch
        patient_email = frappe.db.get_value("Patient", self.patient, "email")
        patient_name = frappe.db.get_value("Patient", self.patient, "patient_name")
        if not patient_email:
            frappe.throw("Patient email not found.")

        if self.status == "Scheduled":
            frappe.sendmail(
                recipients=[patient_email],
                subject="Appointment Scheduled",
                message = f"""
                Dear {patient_name},<br><br>
                Your appointment with Dr. {self.doctor} has been scheduled successfully.<br>
                Appointment Date: {self.appointments_date}<br>
                Time Slot: {self.time_slot}<br>
                Please be on time.<br>
                Best regards,<br>
                Hospital Management Team
                """
            )
        elif self.status == "Completed":
            frappe.sendmail(
                recipients=[patient_email],
                subject="Appointment Completed",
                message = f"""
                Dear {patient_name},<br><br>
                Your appointment with Dr. {self.doctor} has been completed successfully.<br>
                Appointment Date: {self.appointments_date}<br>
                Time Slot: {self.time_slot}<br>
                Please provide your feedback.<br>
                Best regards,<br>
                Hospital Management Team
                """
            )
        elif self.status == "Cancelled":
            frappe.sendmail(
                recipients=[patient_email],
                subject="Appointment Cancelled",
                message = f"""
                Dear {patient_name},<br><br>
                Your appointment with Dr. {self.doctor} has been cancelled.<br>
                Appointment Date: {self.appointments_date}<br>
                Time Slot: {self.time_slot}<br>
                If this is a mistake, please reschedule your appointment.<br>
                Best regards,<br>
                Hospital Management Team
                """
            )