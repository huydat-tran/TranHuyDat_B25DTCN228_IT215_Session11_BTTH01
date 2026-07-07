from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from datetime import datetime
from database import engine, Base, get_db
from schemas import ParkingSlotCreate
import services

Base.metadata.create_all(bind=engine)
app = FastAPI()


def build_response(status_code, message, error, data, path):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


@app.post("/parking-slots")
def create_slot(
    payload: ParkingSlotCreate, request: Request, db: Session = Depends(get_db)
):
    success, code, msg, data = services.process_create_slot(db, payload)
    if not success:
        return build_response(
            code,
            msg,
            "Bad Request" if code == 400 else "Internal Server Error",
            None,
            request.url.path,
        )
    return build_response(code, msg, None, data, request.url.path)


@app.get("/parking-slots")
def get_all(request: Request, db: Session = Depends(get_db)):
    _, code, msg, data = services.process_get_all_slots(db)
    return build_response(code, msg, None, data, request.url.path)


@app.get("/parking-slots/{slot_id}")
def get_detail(slot_id: int, request: Request, db: Session = Depends(get_db)):
    success, code, msg, data = services.process_get_slot_by_id(db, slot_id)
    if not success:
        return build_response(code, msg, "Not Found", None, request.url.path)
    return build_response(code, msg, None, data, request.url.path)
