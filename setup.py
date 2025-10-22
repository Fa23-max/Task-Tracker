"""
Setup script for Task Tracker
"""
import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stdout:
            print(f"Output: {e.stdout}")
        if e.stderr:
            print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {sys.version.split()[0]} is compatible")
    return True

def install_dependencies():
    """Install Python dependencies"""
    if not Path("requirements.txt").exists():
        print("❌ requirements.txt not found")
        return False
    
    return run_command("pip install -r requirements.txt", "Installing dependencies")

def create_env_file():
    """Create .env file from template"""
    if Path(".env").exists():
        print("✅ .env file already exists")
        return True
    
    if not Path("env.example").exists():
        print("❌ env.example not found")
        return False
    
    try:
        with open("env.example", "r") as src:
            content = src.read()
        with open(".env", "w") as dst:
            dst.write(content)
        print("✅ .env file created from template")
        print("⚠️  Please update the database credentials in .env file")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def setup_database():
    """Set up the database"""
    return run_command("python setup_database.py", "Setting up database")

def main():
    """Main setup function"""
    print("🚀 Task Tracker Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        print("❌ Failed to create .env file")
        sys.exit(1)
    
    # Setup database
    print("\n📊 Database Setup")
    print("Please make sure PostgreSQL is running and update the database credentials in .env file")
    print("Then run: python setup_database.py")
    
    print("\n🎉 Setup completed!")
    print("\nNext steps:")
    print("1. Update database credentials in .env file")
    print("2. Run: python setup_database.py")
    print("3. Start the server: python start_server.py")
    print("4. Use the CLI: python task-cli --help")

if __name__ == "__main__":
    main()
