from sqlalchemy import create_engine

DB_URL = "mysql+pymysql://root:sharayu220202@127.0.0.1:3306/satellite_analysis"
engine = create_engine(DB_URL, echo=True, pool_pre_ping=True)

try:
    conn = engine.connect()
    print("✅ Connection successful!")
except Exception as e:
    print("❌ Connection failed:", e)
