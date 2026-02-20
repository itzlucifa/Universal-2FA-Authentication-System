"""
OTP Service Module
------------------
Author: Sumit Nawale
Description: Handles the core logic for generating and verifying
             Time-based One-Time Passwords (TOTP).
Copyright (c) 2026 Sumit Nawale. All rights reserved.

⚠️ CREDIT REQUIREMENT:
If you use this code in your project, you must provide credit to Sumit Nawale.
Required format: "2FA Authentication System by Sumit Nawale"
"""

import pyotp
import smtplib
import logging
from email.message import EmailMessage
from datetime import datetime

class OTPService:
    def __init__(self, sender_email, sender_password):
        """
        Initialize the OTP Service with email credentials.
        """
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.logger = logging.getLogger(__name__)
        
        # In-memory storage for user secrets
        # Structure: { "user_email": "base32_secret" }
        self.user_secrets = {}
        
        # Rate limiting: Track last OTP sent time per email
        self.last_otp_sent = {}

    def _get_totp(self, identifier):
        """
        Retrieves or creates a TOTP object for a specific user.
        Interval is set to 300 seconds (5 minutes).
        """
        if identifier not in self.user_secrets:
            self.user_secrets[identifier] = pyotp.random_base32()
            self.logger.info(f"Generated new TOTP secret for {identifier}")
        
        return pyotp.TOTP(self.user_secrets[identifier], interval=300)

    def generate_otp(self, identifier):
        """Generates the current OTP for a specific user."""
        totp = self._get_totp(identifier)
        return totp.now()

    def verify_otp(self, identifier, input_otp):
        """Verifies the OTP for a specific user."""
        if identifier not in self.user_secrets:
            return False
            
        totp = self._get_totp(identifier)
        return totp.verify(input_otp)

    def send_otp_email(self, receiver_email):
        """Generates an OTP and sends it to the receiver's email."""
        if not self.sender_email or not self.sender_password:
            error_msg = "Sender credentials not configured"
            self.logger.error(error_msg)
            return False, error_msg

        # Rate limiting: Don't send OTP more than once per minute per email
        current_time = datetime.utcnow().timestamp()
        if receiver_email in self.last_otp_sent:
            time_diff = current_time - self.last_otp_sent[receiver_email]
            if time_diff < 60:  # 1 minute cooldown
                remaining_time = int(60 - time_diff)
                error_msg = f"Please wait {remaining_time} seconds before requesting another OTP"
                self.logger.warning(f"Rate limit hit for {receiver_email}")
                return False, error_msg

        try:
            # Generate OTP specifically for this receiver
            otp = self.generate_otp(receiver_email)
            
            msg = EmailMessage()
            msg.set_content(f"Your OTP code is: {otp}\n\nThis code will expire in 5 minutes.\n\nIf you didn't request this, please ignore this email.")
            msg['Subject'] = "Your Login OTP Code"
            msg['From'] = self.sender_email
            msg['To'] = receiver_email

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(self.sender_email, self.sender_password)
                smtp.send_message(msg)
            
            # Update rate limiting tracker
            self.last_otp_sent[receiver_email] = current_time
            
            self.logger.info(f"OTP sent successfully to {receiver_email}")
            return True, "Email sent successfully"
            
        except smtplib.SMTPAuthenticationError as e:
            error_msg = "Email authentication failed. Check your credentials."
            self.logger.error(f"SMTP Authentication Error: {str(e)}")
            return False, error_msg
        except smtplib.SMTPException as e:
            error_msg = "Email service error. Please try again later."
            self.logger.error(f"SMTP Error: {str(e)}")
            return False, error_msg
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            self.logger.error(f"Unexpected error in send_otp_email: {str(e)}")
            return False, error_msg
