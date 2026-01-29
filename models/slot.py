from typing import List
from models.token import Token

class Slot:
    def __init__(self, slot_id: str, doctor_id: str, capacity: int):
        self.slot_id = slot_id
        self.doctor_id = doctor_id
        self.capacity = capacity
        self.tokens: List[Token] = []

    def has_space(self):
        return len(self.tokens) < self.capacity
