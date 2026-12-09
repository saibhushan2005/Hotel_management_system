from sqlalchemy.orm import sessionmaker
from database import engine


SessionLocal=sessionmaker(bind=engine)


# Database connection dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
