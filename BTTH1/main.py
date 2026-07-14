from database import Base, engine
from supply_chain_models import *

Base.metadata.create_all(engine)

