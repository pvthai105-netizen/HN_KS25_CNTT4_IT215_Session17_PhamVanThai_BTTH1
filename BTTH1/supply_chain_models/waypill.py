from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Float
from database import Base

class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    tracking_number = Column(String(100), nullable=False)
    shipping_status = Column(String(100), nullable=False)

    package_id = Column(Integer, ForeignKey("packages.id"), unique=True) 
    
    package = relationship("Package", back_populates="waypill")

    
    