#models is a way fow sqlalchemy to be able to understand what kind of database tables 
# we are going to be creating within our db in the future
# a databse model is going to be the actual record that is inside a db table

from database import Base
from sqlalchemy import Column, Integer, String, Boolean

class Todos(Base):
    __tablename__ = 'todos'

    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    complete = Column(Boolean,default=False)



