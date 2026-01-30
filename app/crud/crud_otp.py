from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.user import OTP

class CRUDOTP(CRUDBase[OTP, OTP, OTP]):
    def create_otp(self, db: Session, *, phone: str, otp_code: str, expires_at: datetime) -> OTP:
        db_obj = OTP(
            phone=phone,
            otp_code=otp_code,
            expires_at=expires_at
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_valid_otp(self, db: Session, *, phone: str, otp_code: str) -> Optional[OTP]:
        return db.query(OTP).filter(
            OTP.phone == phone,
            OTP.otp_code == otp_code,
            OTP.is_used == False,
            OTP.expires_at > datetime.utcnow()
        ).first()

    def mark_as_used(self, db: Session, *, db_obj: OTP) -> OTP:
        db_obj.is_used = True
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

otp = CRUDOTP(OTP)
