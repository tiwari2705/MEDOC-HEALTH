from fastapi import FastAPI
from routes.token_routes import router
from database import slots
from models.slot import Slot

app = FastAPI(title="OPD Token Allocation Engine")

slots["D1-9"] = Slot("D1-9", "D1", 3)
slots["D1-10"] = Slot("D1-10", "D1", 3)
slots["D2-9"] = Slot("D2-9", "D2", 2)
slots["D3-9"] = Slot("D3-9", "D3", 2)

app.include_router(router)
