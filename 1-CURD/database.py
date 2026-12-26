from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

URL="postgresql+psycopg2://postgres:1234@localhost:5432/college"
# 1.CREATING ENGINE
engine = create_engine(URL)

# 2.DEFINING A SESSION
SessionLocal = sessionmaker (
    autocommit = False,
    autoflush = False,
    bind = engine
)

# 3.DEPENDENCY FUNCTION for session Object
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
