from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, Enum, Integer, String, func
from app.db.base_class import Base

class User(Base):
    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String(20), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    password_hash = Column(String(255), nullable=True)
    full_name = Column(String(100), nullable=True)
    gender = Column(String(20), nullable=True)  # Enum: male, female, other
    is_active = Column(Boolean(), default=True)
    is_superadmin = Column(Boolean(), default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class OTP(Base):
    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String(20), index=True, nullable=False)
    otp_code = Column(String(10), nullable=False)
    expires_at = Column(DateTime, nullable=False)
    is_used = Column(Boolean(), default=False)
