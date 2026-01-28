from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Use your MySQL username/password
DB_URL = "mysql+pymysql://root:sharayu220202@127.0.0.1:3306/satellite_analysis"

engine = create_engine(DB_URL, echo=True, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

