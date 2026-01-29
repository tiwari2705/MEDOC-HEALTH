from enum import IntEnum
import uuid

class Priority(IntEnum):
    EMERGENCY = 1
    PAID = 2
    FOLLOW_UP = 3
    NORMAL = 4

class Token:
    def __init__(self, patient_name, doctor_id, slot_id, priority: Priority):
        self.id = str(uuid.uuid4())
        self.patient_name = patient_name
        self.doctor_id = doctor_id
        self.slot_id = slot_id
        self.priority = priority
        self.status = "ACTIVE"
