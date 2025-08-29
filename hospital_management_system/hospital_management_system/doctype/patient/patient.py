# Copyright (c) 2025, Ravendra singh and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import re

class Patient(Document):
    def validate(self):
        if self.email and not re.match(r"[^@]+@[^@]+\.[^@]+", self.email):
            frappe.throw("Invalid Email Address")
