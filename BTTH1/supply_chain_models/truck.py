from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Float
from database import Base
from supply_chain_models import package_truck


class Truck(Base):
    __tablename__ = "trucks"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    license_plate = Column(String(100), nullable=False, unique=True)

    
    packages = relationship("Package", secondary=package_truck, back_populates="trucks")


    