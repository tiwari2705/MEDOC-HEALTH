from database import slots
from models.slot import Slot
from routes.token_routes import book_token, emergency

def simulate_day():
    slots["D1-9"] = Slot("D1-9", "D1", 3)
    slots["D1-10"] = Slot("D1-10", "D1", 3)

    book_token("A", "D1", "D1-9", 4)
    book_token("B", "D1", "D1-9", 3)
    book_token("C", "D1", "D1-9", 2)

    emergency("CRITICAL", "D1", "D1-9")

    for slot_id, slot in slots.items():
        print(slot_id, [(t.patient_name, t.priority.name) for t in slot.tokens])
