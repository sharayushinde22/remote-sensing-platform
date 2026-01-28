from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:sharayu220202@localhost:3306/satellite_analysis"

engine = create_engine(DB_URL, echo=True)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


