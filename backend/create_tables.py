from backend.database import engine, Base
from backend.models import User, AnalysisResult

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully ✅")
