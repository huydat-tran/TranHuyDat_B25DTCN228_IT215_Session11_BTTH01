from sqlalchemy.orm import Session
from models import ParkingSlotModel
from schemas import ParkingSlotCreate


def process_create_slot(db: Session, payload: ParkingSlotCreate):
    existing = (
        db.query(ParkingSlotModel)
        .filter(ParkingSlotModel.slot_code == payload.slot_code)
        .first()
    )
    if existing:
        return False, 400, "Mã vị trí đã tồn tại", None

    new_slot = ParkingSlotModel(**payload.dict())
    db.add(new_slot)

    try:
        db.commit()
        db.refresh(new_slot)
        return True, 201, "Thêm vị trí thành công", new_slot

    except Exception:
        db.rollback()
        return False, 500, "Lỗi hệ thống khi lưu dữ liệu", None


def process_get_all_slots(db: Session):
    slots = db.query(ParkingSlotModel).all()
    return True, 200, "Lấy danh sách thành công", slots


def process_get_slot_by_id(db: Session, slot_id: int):
    slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    if not slot:
        return False, 404, "Parking slot not found", None
    return True, 200, "Thành công", slot
