#!/usr/bin/env python3
"""
Flask EV API Runner Script
This script provides different ways to run your Flask application
"""

import os
import sys
from dotenv import load_dotenv
from app import app
from config import get_config

# Load environment variables
load_dotenv()

# Get configuration
config_class = get_config()

def run_development():
    """Run in development mode - accessible from any host"""
    print("🚀 Starting Flask EV API in DEVELOPMENT mode...")
    print(f"📡 Server will be accessible from any host at: http://{config_class.HOST}:{config_class.PORT}")
    print(f"🔧 Debug mode: {'ON' if config_class.DEBUG else 'OFF'}")
    print("🌐 CORS: Enabled for all origins")
    print("-" * 50)
    
    app.run(
        host=config_class.HOST,
        port=config_class.PORT,
        debug=config_class.DEBUG
    )

def run_production():
    """Run in production mode"""
    print("🚀 Starting Flask EV API in PRODUCTION mode...")
    print(f"📡 Server will be accessible from any host at: http://{config_class.HOST}:{config_class.PORT}")
    print("🔧 Debug mode: OFF")
    print("🌐 CORS: Enabled for all origins")
    print("-" * 50)
    
    app.run(
        host=config_class.HOST,
        port=config_class.PORT,
        debug=False
    )

def run_local():
    """Run in local mode - only accessible from localhost"""
    print("🚀 Starting Flask EV API in LOCAL mode...")
    print(f"📡 Server will be accessible only from: http://localhost:{config_class.PORT}")
    print(f"🔧 Debug mode: {'ON' if config_class.DEBUG else 'OFF'}")
    print("🌐 CORS: Enabled for all origins")
    print("-" * 50)
    
    app.run(
        host='127.0.0.1',
        port=config_class.PORT,
        debug=config_class.DEBUG
    )

def run_custom():
    """Run with custom host and port"""
    host = input(f"Enter host (default: {config_class.HOST}): ").strip() or config_class.HOST
    port = input(f"Enter port (default: {config_class.PORT}): ").strip() or str(config_class.PORT)
    debug_input = input(f"Enable debug mode? (y/n, default: {'y' if config_class.DEBUG else 'n'}): ").strip().lower()
    debug = debug_input == 'y' if debug_input else config_class.DEBUG
    
    print(f"🚀 Starting Flask EV API...")
    print(f"📡 Server will be accessible at: http://{host}:{port}")
    print(f"🔧 Debug mode: {'ON' if debug else 'OFF'}")
    print(f"🌐 CORS: Enabled for all origins")
    print("-" * 50)
    
    app.run(
        host=host,
        port=int(port),
        debug=debug
    )

if __name__ == "__main__":
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        if mode == 'dev' or mode == 'development':
            run_development()
        elif mode == 'prod' or mode == 'production':
            run_production()
        elif mode == 'local':
            run_local()
        elif mode == 'custom':
            run_custom()
        else:
            print("❌ Invalid mode. Available modes:")
            print("  python run.py dev        - Development mode (accessible from any host)")
            print("  python run.py prod       - Production mode")
            print("  python run.py local      - Local mode (localhost only)")
            print("  python run.py custom     - Custom configuration")
            print("  python run.py            - Interactive mode selection")
    else:
        print("🚀 Flask EV API Runner")
        print("=" * 30)
        print("Select run mode:")
        print("1. Development (accessible from any host)")
        print("2. Production")
        print("3. Local (localhost only)")
        print("4. Custom configuration")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            run_development()
        elif choice == '2':
            run_production()
        elif choice == '3':
            run_local()
        elif choice == '4':
            run_custom()
        else:
            print("❌ Invalid choice. Exiting...")
