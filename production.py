#!/usr/bin/env python3
"""
Production Deployment Script for 2FA System
Author: Sumit Nawale
Description: Production-ready WSGI server configuration
"""

import os
from dotenv import load_dotenv
from app import app

# Load environment variables
load_dotenv()

# Production configuration
if __name__ == '__main__':
    # Use Gunicorn or Waitress for production
    # This script is for development with production settings
    
    # Security: Ensure debug mode is disabled in production
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    port = int(os.getenv('PORT', 5000))
    
    if debug_mode:
        print("⚠️  WARNING: Debug mode is enabled! Not recommended for production!")
    
    print(f"🚀 Starting 2FA Authentication System on port {port}")
    print("📊 Health check available at /health")
    print("🔐 API endpoints at /api/send-otp and /api/verify-otp")
    
    # Production-ready server settings
    app.run(
        debug=debug_mode,
        host='0.0.0.0',
        port=port,
        threaded=True  # Enable threading for better performance
    )
