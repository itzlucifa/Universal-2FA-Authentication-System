"""
Universal 2FA System
-------------------
Author: Sumit Nawale
Description: Main application entry point for the 2FA Microservice.
             Provides REST API endpoints and a Web UI.
Copyright (c) 2026 Sumit Nawale. All rights reserved.

⚠️ CREDIT REQUIREMENT:
If you use this code in your project, you must provide credit to Sumit Nawale.
Required format: "2FA Authentication System by Sumit Nawale"
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import os
import re
import logging
from datetime import datetime
from dotenv import load_dotenv
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from otp_service import OTPService

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('2fa_system.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', os.urandom(24))

# Configure CORS
CORS(app, resources={
    r"/api/*": {
        "origins": os.getenv('CORS_ORIGINS', '*').split(','),
        "methods": ["GET", "POST", "OPTIONS"]
    }
})

# Configure rate limiting
limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

# Configuration with validation
def validate_config():
    """Validate required environment variables."""
    required_vars = ['SENDER_EMAIL', 'SENDER_PASSWORD']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        logger.error(f"Missing required environment variables: {missing_vars}")
        raise ValueError(f"Missing required environment variables: {missing_vars}")

# Validate configuration on startup
try:
    validate_config()
except ValueError as e:
    logger.warning(f"Configuration validation failed: {e}")

USERNAME = os.getenv("APP_USERNAME", "admin")
PASSWORD = os.getenv("APP_PASSWORD", "secure123")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

# Initialize OTP Service
otp_service = OTPService(SENDER_EMAIL, SENDER_PASSWORD)

# Input validation functions
def is_valid_email(email):
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def is_valid_otp(otp):
    """Validate OTP format (6 digits)."""
    return re.match(r'^\d{6}$', otp) is not None

def sanitize_input(input_string):
    """Sanitize user input."""
    if not input_string:
        return ""
    # Remove potentially harmful characters
    return re.sub(r'[<>"\'\;]', '', input_string.strip())

# ==========================================
# Health Check Endpoint
# ==========================================

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for monitoring."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "2.0.1",
        "service": "2FA Authentication System"
    }), 200

# ==========================================
# REST API Endpoints (For any language)
# ==========================================

@app.route('/api/send-otp', methods=['POST'])
@limiter.limit("5 per minute")
def api_send_otp():
    """
    API Endpoint to send an OTP to a specific email.
    Expected JSON: { "email": "user@example.com" }
    """
    try:
        data = request.get_json()
        if not data:
            logger.warning("No JSON data received in send-otp request")
            return jsonify({"status": "error", "message": "Invalid JSON data"}), 400
            
        email = sanitize_input(data.get('email', ''))

        if not email:
            logger.warning("Email field is missing in send-otp request")
            return jsonify({"status": "error", "message": "Email is required"}), 400
            
        if not is_valid_email(email):
            logger.warning(f"Invalid email format attempted: {email}")
            return jsonify({"status": "error", "message": "Invalid email format"}), 400

        success, message = otp_service.send_otp_email(email)
        
        if success:
            logger.info(f"OTP sent successfully to {email}")
            return jsonify({"status": "success", "message": "OTP sent successfully"}), 200
        else:
            logger.error(f"Failed to send OTP to {email}: {message}")
            return jsonify({"status": "error", "message": message}), 500
            
    except Exception as e:
        logger.error(f"Unexpected error in send-otp: {str(e)}")
        return jsonify({"status": "error", "message": "Internal server error"}), 500

@app.route('/api/verify-otp', methods=['POST'])
@limiter.limit("10 per minute")
def api_verify_otp():
    """
    API Endpoint to verify an OTP for a specific email.
    Expected JSON: { "email": "user@example.com", "otp": "123456" }
    """
    try:
        data = request.get_json()
        if not data:
            logger.warning("No JSON data received in verify-otp request")
            return jsonify({"status": "error", "message": "Invalid JSON data"}), 400
            
        email = sanitize_input(data.get('email', ''))
        otp = sanitize_input(data.get('otp', ''))

        if not email or not otp:
            logger.warning("Email or OTP field is missing in verify-otp request")
            return jsonify({"status": "error", "message": "Email and OTP are required"}), 400
            
        if not is_valid_email(email):
            logger.warning(f"Invalid email format attempted: {email}")
            return jsonify({"status": "error", "message": "Invalid email format"}), 400
            
        if not is_valid_otp(otp):
            logger.warning(f"Invalid OTP format attempted: {otp}")
            return jsonify({"status": "error", "message": "OTP must be 6 digits"}), 400

        is_valid = otp_service.verify_otp(email, otp)
        
        if is_valid:
            logger.info(f"OTP verified successfully for {email}")
            return jsonify({"status": "success", "message": "OTP verified successfully", "valid": True}), 200
        else:
            logger.warning(f"Invalid OTP attempt for {email}")
            return jsonify({"status": "error", "message": "Invalid or expired OTP", "valid": False}), 401
            
    except Exception as e:
        logger.error(f"Unexpected error in verify-otp: {str(e)}")
        return jsonify({"status": "error", "message": "Internal server error"}), 500


# ==========================================
# Web Interface Routes (Demo Client)
# ==========================================

@app.route('/', methods=['GET', 'POST'])
@limiter.limit("10 per minute")
def login():
    if request.method == 'POST':
        try:
            user = sanitize_input(request.form.get('username', ''))
            pw = request.form.get('password', '')

            if not user or not pw:
                logger.warning("Login attempt with missing username or password")
                return render_template('login.html', error="Username and password are required")

            if user == USERNAME and pw == PASSWORD:
                logger.info(f"Successful login for user: {user}")
                
                # Generate and send OTP using the reusable service
                success, message = otp_service.send_otp_email(RECEIVER_EMAIL)
                
                if success:
                    session['pending_user'] = RECEIVER_EMAIL  # Use email as identifier
                    session['login_time'] = datetime.utcnow().isoformat()
                    return redirect(url_for('verify'))
                else:
                    logger.error(f"Failed to send OTP: {message}")
                    return render_template('login.html', error=f"Failed to send OTP: {message}")
            else:
                logger.warning(f"Failed login attempt for user: {user}")
                return render_template('login.html', error="Invalid username or password")
                
        except Exception as e:
            logger.error(f"Unexpected error in login: {str(e)}")
            return render_template('login.html', error="An error occurred. Please try again.")
            
    return render_template('login.html')

@app.route('/verify', methods=['GET', 'POST'])
@limiter.limit("20 per minute")
def verify():
    if 'pending_user' not in session:
        logger.warning("Access to verify page without pending session")
        return redirect(url_for('login'))

    # Check session timeout (10 minutes)
    login_time = session.get('login_time')
    if login_time:
        login_datetime = datetime.fromisoformat(login_time.replace('Z', '+00:00'))
        if (datetime.utcnow() - login_datetime.replace(tzinfo=None)).total_seconds() > 600:
            logger.warning("Session expired for user")
            session.clear()
            return redirect(url_for('login'))

    user_email = session['pending_user']

    if request.method == 'POST':
        try:
            entered_otp = sanitize_input(request.form.get('otp', ''))
            
            if not entered_otp:
                return render_template('verify.html', error="OTP is required")
                
            if not is_valid_otp(entered_otp):
                return render_template('verify.html', error="OTP must be 6 digits")
            
            # Verify OTP using the service with the email identifier
            if otp_service.verify_otp(user_email, entered_otp):
                logger.info(f"Successful OTP verification for {user_email}")
                session.pop('pending_user', None)
                session.pop('login_time', None)
                session['authenticated'] = True
                session['auth_time'] = datetime.utcnow().isoformat()
                return redirect(url_for('success'))
            else:
                logger.warning(f"Invalid OTP attempt for {user_email}")
                return render_template('verify.html', error="Invalid or expired OTP")
                
        except Exception as e:
            logger.error(f"Unexpected error in verify: {str(e)}")
            return render_template('verify.html', error="An error occurred. Please try again.")

    return render_template('verify.html')

@app.route('/success')
def success():
    if not session.get('authenticated'):
        logger.warning("Access to success page without authentication")
        return redirect(url_for('login'))
        
    # Check session timeout (30 minutes for authenticated session)
    auth_time = session.get('auth_time')
    if auth_time:
        auth_datetime = datetime.fromisoformat(auth_time.replace('Z', '+00:00'))
        if (datetime.utcnow() - auth_datetime.replace(tzinfo=None)).total_seconds() > 1800:
            logger.warning("Authenticated session expired")
            session.clear()
            return redirect(url_for('login'))
    
    return render_template('success.html')

@app.route('/logout')
def logout():
    user_email = session.get('pending_user') or session.get('authenticated_user', 'Unknown')
    logger.info(f"User logout: {user_email}")
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    # Security: Use environment variable for debug mode
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    port = int(os.getenv('PORT', 5000))
    
    if debug_mode:
        logger.warning("Running in DEBUG mode - not recommended for production!")
    
    logger.info(f"Starting Flask server on port {port}...")
    logger.info("API available at /api/send-otp and /api/verify-otp")
    logger.info("Health check available at /health")
    
    app.run(debug=debug_mode, port=port, host='0.0.0.0')
