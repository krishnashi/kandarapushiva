from sqlalchemy import Integer,String, Column
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True)
    name = Column(String)
    age = Column(Integer)

