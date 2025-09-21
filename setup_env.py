#!/usr/bin/env python3
"""
Environment Setup Script for EV API
This script helps create a .env file with the necessary environment variables.
"""

import os


def create_env_file():
    """Create a .env file with default configuration."""
    
    env_content = """# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# MongoDB Configuration
MONGODB_DB=ev
MONGODB_HOST=mongodb+srv://r35711082:UTvrAUGKgEaQ4HwU@notedatabase.krv2m.mongodb.net
MONGODB_TLS=True
MONGODB_TLS_ALLOW_INVALID_CERTIFICATES=True

# Security Configuration
SECRET_KEY=your-secret-key-here-change-in-production

# CORS Configuration
CORS_ORIGINS=*

# Application Configuration
APP_NAME=EV API
APP_VERSION=1.0.0
"""
    
    env_file_path = '.env'
    
    if os.path.exists(env_file_path):
        print(f"⚠️  {env_file_path} already exists!")
        overwrite = input("Do you want to overwrite it? (y/n): ").strip().lower()
        if overwrite != 'y':
            print("❌ Setup cancelled.")
            return
    
    try:
        with open(env_file_path, 'w') as f:
            f.write(env_content)
        print(f"✅ {env_file_path} created successfully!")
        print("\n📝 Next steps:")
        print("1. Review and update the configuration in .env file")
        print("2. Change the SECRET_KEY for production use")
        print("3. Update MongoDB connection details if needed")
        print("4. Run your application with: python run.py")
        
    except Exception as e:
        print(f"❌ Error creating {env_file_path}: {e}")


def show_env_template():
    """Show the environment variables template."""
    print("📋 Environment Variables Template:")
    print("=" * 50)
    print("""
# Flask Configuration
FLASK_ENV=development          # Environment (development/production/testing)
FLASK_DEBUG=True              # Debug mode (True/False)
FLASK_HOST=0.0.0.0           # Host to bind to
FLASK_PORT=5000              # Port to bind to

# MongoDB Configuration
MONGODB_DB=ev                # Database name
MONGODB_HOST=mongodb+srv://... # MongoDB connection string
MONGODB_TLS=True             # Enable TLS (True/False)
MONGODB_TLS_ALLOW_INVALID_CERTIFICATES=True # Allow invalid certificates

# Security Configuration
SECRET_KEY=your-secret-key-here # Secret key for Flask sessions

# CORS Configuration
CORS_ORIGINS=*               # CORS origins (* for all, or comma-separated list)

# Application Configuration
APP_NAME=EV API              # Application name
APP_VERSION=1.0.0            # Application version
""")


if __name__ == "__main__":
    print("🚀 EV API Environment Setup")
    print("=" * 30)
    print("1. Create .env file")
    print("2. Show environment template")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == '1':
        create_env_file()
    elif choice == '2':
        show_env_template()
    elif choice == '3':
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice. Exiting...")

