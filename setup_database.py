"""
Database setup script
"""
import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def setup_database():
    """Create database and tables"""
    try:
        # Get database configuration
        db_host = os.getenv("DB_HOST", "localhost")
        db_port = os.getenv("DB_PORT", "5432")
        db_name = os.getenv("DB_NAME", "tasktracker")
        db_user = os.getenv("DB_USER", "postgres")
        db_password = os.getenv("DB_PASSWORD", "admin")
        
        # Create database URL for connection (without database name)
        base_url = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/postgres"
        
        # Connect to PostgreSQL server
        engine = create_engine(base_url)
        
        with engine.connect() as conn:
            # Check if database exists
            result = conn.execute(text(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'"))
            if result.fetchone() is None:
                # Create database
                conn.execute(text(f"CREATE DATABASE {db_name}"))
                print(f"Database '{db_name}' created successfully")
            else:
                print(f"Database '{db_name}' already exists")
        
        # Create tables
        from database import engine as app_engine, Base
        Base.metadata.create_all(bind=app_engine)
        print("Tables created successfully")
        
    except Exception as e:
        print(f"Error setting up database: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    setup_database()
