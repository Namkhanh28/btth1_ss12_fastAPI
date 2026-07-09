from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DBL_URL = 'mysql+pymysql://root:minhhaycuoi2006@localhost:3306/menu_db'

engine = create_engine(DBL_URL)
Base = declarative_base()


localSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = localSession()
    try:
        yield db
    finally:
        db.close()
        
