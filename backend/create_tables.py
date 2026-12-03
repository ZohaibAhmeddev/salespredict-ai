from app.db.base import Base
from app.db.session import engine
import app.models

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Database tables created successfully.")