from sqlalchemy import create_engine
from sqlalchemy.orm import Session,sessionmaker

URL="postgresql+psycopg2://postgres:1234@localhost:5432/college"

#create engine
engine = create_engine(URL)

SessionLoacal = sessionmaker(
    autocommit = False ,
    autoflush = False,
    bind = engine
)

def get_db():
    db = SessionLoacal()
    try:
        yield db
    finally:
        db.close()
