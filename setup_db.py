from sqlalchemy import create_engine
from models.user_model import Base

# Create an engine for SQLite DB file named users.db
engine = create_engine('sqlite:///users.db')

# Create all tables defined in the Base metadata (i.e., User table)
Base.metadata.create_all(engine)

print("Database and tables created successfully!")