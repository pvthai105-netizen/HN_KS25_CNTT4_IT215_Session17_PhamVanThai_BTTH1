from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Float
from database import Base
from supply_chain_models import package_truck

class Package(Base):
    __tablename__ = "packages"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    package_code = Column(String(100), nullable=False, unique=True)
    weight = Column(Float, nullable=False)

    warehouse_id = Column(Integer, ForeignKey("warehouses.id")) 
    

    warehouse = relationship("Warehouse", back_populates="package")
    waypill = relationship("Waypill", back_populates="package", uselist=False)
    trucks = relationship("Truck", secondary=package_truck, back_populates="packages")


    