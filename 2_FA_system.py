"""
2FA System (CLI Version)
------------------------
Author: Sumit Nawale
Description: A standalone command-line interface for testing 2FA logic.
Copyright (c) 2026 Sumit Nawale. All rights reserved.

⚠️ CREDIT REQUIREMENT:
If you use this code in your project, you must provide credit to Sumit Nawale.
Required format: "2FA Authentication System by Sumit Nawale"
"""

import pyotp
import smtplib
import os
import getpass
from email.message import EmailMessage
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Step 1: User database (Loaded from environment variables for security)
USERNAME = os.getenv("APP_USERNAME", "admin")
PASSWORD = os.getenv("APP_PASSWORD", "secure123")

# Email Settings
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

# Step 2: Generate secret key for OTP
# Note: In a production system, this secret should be stored persistently per user.
# We set interval=300 (5 minutes) because email delivery can be slow.
# Standard 30s TOTP is often too short for email-based 2FA.
secret = pyotp.random_base32()
totp = pyotp.TOTP(secret, interval=300)

def send_otp_email(otp):
    if not all([SENDER_EMAIL, SENDER_PASSWORD, RECEIVER_EMAIL]):
        print("❌ Error: Email configuration is missing in environment variables.")
        return False

    msg = EmailMessage()
    msg.set_content(f"Your OTP code is: {otp}")
    msg['Subject'] = "Your Login OTP Code"
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
            smtp.send_message(msg)
        return True
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
        return False

def main():
    print("=== 2FA Login System ===")

    user = input("Enter username: ")
    pw = getpass.getpass("Enter password: ")

    if user == USERNAME and pw == PASSWORD:
        print("Password correct. Sending OTP...")

        otp = totp.now()
        if send_otp_email(otp):
            entered_otp = input("Enter OTP sent to your email: ")

            if totp.verify(entered_otp):
                print("✅ Login Successful with 2FA!")
            else:
                print("❌ Invalid OTP. Access Denied.")
        else:
            print("❌ Could not send OTP. Please check your email settings.")
    else:
        print("❌ Wrong username or password.")

if __name__ == "__main__":
    main()
