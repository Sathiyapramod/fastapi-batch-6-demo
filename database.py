from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

username = "postgres"
password = "root"
hostname = "localhost"
port = 5432
db_name = "section-a"

DB_URL = f"postgresql+psycopg2://{username}:{password}@{hostname}:{port}/{db_name}"

# makes setup to call the DB 
engine = create_engine(DB_URL)

# create a Session 
# Dialing operation
SessionLocal = sessionmaker(bind=engine)

# Base
Base = declarative_base()

def connect_to_db():
    # Calling Operation
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

