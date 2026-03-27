from sqlalchemy import Column,Integer,String,Float
from datetime import datetime
import enum

from app.database import Base
class Category(str,enum.Enum):
    Transport = "trnsport"
    Medical = "medical"
    Others= "others"

class Expence(Base):
    __tablename__ = "expences"
    id = Column(Integer, primary_key=True, index=True)
    name =  Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String,default=Category.Others)