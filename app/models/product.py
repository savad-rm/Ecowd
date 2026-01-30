from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text, Numeric
from app.db.base_class import Base

class Product(Base):
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    category = Column(String(100), index=True, nullable=True)
    stock_qty = Column(Integer, default=0)
    image_url = Column(String(500), nullable=True)
    is_active = Column(Boolean(), default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
