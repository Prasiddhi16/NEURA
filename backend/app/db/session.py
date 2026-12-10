# app/db/session.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings

engine = create_engine(settings.database_url)  #create_engine opens connection to PostgreSQL
SessionLocal = sessionmaker(bind=engine, autoflush=False) #sessionmaker makes sessions(conversations with db)

class Base(DeclarativeBase):   #parent from which every model inherits
    pass

def get_db():   #generator: opens a session with yield and always closes it in finally
    
    db = SessionLocal()
    try: 
        yield db #the route uses this session
    finally:
        db.close()  #always closed afterwards
