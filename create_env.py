"""
Script to create the .env file with the correct configuration
"""
import os

def create_env_file():
    """Create .env file with the correct database configuration"""
    env_content = """DATABASE_URL=postgresql://postgres:admin@localhost:5432/tasktracker
DB_HOST=localhost
DB_PORT=5432
DB_NAME=tasktracker
DB_USER=postgres
DB_PASSWORD=admin
API_HOST=127.0.0.1
API_PORT=8000"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ .env file created successfully!")
        print("📁 Location: .env")
        print("🔧 Configuration:")
        print("   - Database: tasktracker")
        print("   - User: postgres")
        print("   - Password: admin")
        print("   - Host: localhost:5432")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        print("Please create the .env file manually with the following content:")
        print("\n" + "="*50)
        print(env_content)
        print("="*50)
        return False

if __name__ == "__main__":
    create_env_file()
