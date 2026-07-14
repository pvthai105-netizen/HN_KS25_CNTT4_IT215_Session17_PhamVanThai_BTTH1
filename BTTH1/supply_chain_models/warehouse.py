from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Warehouse(Base):
    __tablename__ = "warehouses"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    warehouse_name = Column(String(100), nullable=False)
    location = Column(String(100), nullable=False) 

    package = relationship("Package", back_populates="werehouse")

    