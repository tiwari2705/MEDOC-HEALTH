from fastapi import APIRouter
from models.token import Token, Priority
from services.allocator import allocate_token
from database import tokens, slots

router = APIRouter()

@router.post("/token/book")
def book_token(patient: str, doctor_id: str, slot_id: str, priority: Priority):
    token = Token(patient, doctor_id, slot_id, priority)
    allocate_token(token)
    return {"token_id": token.id, "status": "CONFIRMED"}

@router.post("/token/emergency")
def emergency(patient: str, doctor_id: str, slot_id: str):
    token = Token(patient, doctor_id, slot_id, Priority.EMERGENCY)
    allocate_token(token)
    return {"token_id": token.id, "status": "EMERGENCY_CONFIRMED"}

@router.post("/token/cancel/{token_id}")
def cancel(token_id: str):
    token = tokens[token_id]
    token.status = "CANCELLED"
    slots[token.slot_id].tokens.remove(token)
    return {"status": "CANCELLED"}

@router.get("/schedule/{doctor_id}")
def schedule(doctor_id: str):
    result = {}
    for slot in slots.values():
        if slot.doctor_id == doctor_id:
            result[slot.slot_id] = [
                (t.patient_name, t.priority.name) for t in slot.tokens
            ]
    return result
