from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import Integer,String

class Base(DeclarativeBase):
    pass
    
class User(Base):

    __tablename__ = "user"
    
    id : Mapped[int] = mapped_column(Integer , primary_key = True , autoincrement = True)
    name : Mapped[str]
    email : Mapped[str]
    password : Mapped[str]
    
    
    