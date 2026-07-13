from sqlalchemy.orm import Session

from app.models.device import Device
from app.schemas.device import DeviceCreate, DeviceUpdate


class DeviceRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Device).all()

    def get_by_id(self, device_id: int):
        return (
            self.db.query(Device)
            .filter(Device.id == device_id)
            .first()
        )

    def get_by_code(self, device_code: str):
        return (
            self.db.query(Device)
            .filter(Device.device_code == device_code)
            .first()
        )

    def create(self, device: DeviceCreate):

        db_device = Device(
            **device.model_dump()
        )

        self.db.add(db_device)
        self.db.commit()
        self.db.refresh(db_device)

        return db_device

    def update(
        self,
        db_device: Device,
        device: DeviceUpdate,
    ):

        update_data = device.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_device, key, value)

        self.db.commit()
        self.db.refresh(db_device)

        return db_device

    def delete(
        self,
        db_device: Device,
    ):

        self.db.delete(db_device)
        self.db.commit()