# 🚀 Quick Setup Guide
## Universal 2FA Authentication System

**👨‍💻 Created by: Sumit Nawale**  
**📅 Version: 2.1.0 (Production Ready)**  
**📧 Contact: For support or inquiries, please contact Sumit Nawale**

---

## ⚠️ IMPORTANT - CREDIT NOTICE

**This 2FA Authentication System was created by Sumit Nawale.**  
If you use this system in your project, you **must** provide proper credit to the original author.

### Required Credit Format:
```text
2FA Authentication System by Sumit Nawale
Original Author: Sumit Nawale
GitHub: [Your GitHub Profile]
```

### In Code Comments:
```javascript
/**
 * 2FA Authentication Integration
 * Original System by Sumit Nawale
 * https://github.com/sumitnawale/2fa-system
 */
```

---

## 🎯 5-Minute Quick Start

### Step 1: Download/Clone
```bash
git clone <repository-url>
cd two-factor-authentication-system-main
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Email (Required)
```bash
# Copy the example file
cp .env.example .env

# Edit .env file with your credentials
```

### Step 4: Start the Service
```bash
python app.py
```

### Step 5: Test It!
Open your browser and go to: `http://localhost:5000`

---

## 📧 Gmail Setup (Required for OTP)

### 1. Enable 2-Factor Authentication
1. Go to your Google Account settings
2. Security → 2-Step Verification
3. Enable 2FA

### 2. Generate App Password
1. Go to Google Account → Security
2. 2-Step Verification → App passwords
3. Select "Mail" and your device
4. Copy the 16-character password

### 3. Configure .env
```bash
# Replace with your actual credentials
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_16_character_app_password
RECEIVER_EMAIL=receiver_email@gmail.com
```

---

## 🔧 Configuration Guide

### Basic .env Setup
```bash
# === REQUIRED FIELDS ===
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
RECEIVER_EMAIL=test@example.com

# === SECURITY (Change in Production) ===
FLASK_SECRET_KEY=your_unique_secret_key_here
APP_USERNAME=admin
APP_PASSWORD=your_secure_password

# === PRODUCTION SETTINGS ===
FLASK_DEBUG=False
PORT=5000

# === CORS (Optional) ===
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

---

## 🌐 Integration Examples

### JavaScript/React
```javascript
// Credit: 2FA System by Sumit Nawale
class TwoFactorAuth {
  constructor(apiUrl = 'http://localhost:5000') {
    this.apiUrl = apiUrl;
  }

  async sendOTP(email) {
    try {
      const response = await fetch(`${this.apiUrl}/api/send-otp`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email })
      });
      return await response.json();
    } catch (error) {
      console.error('2FA Error:', error);
      throw error;
    }
  }

  async verifyOTP(email, otp) {
    try {
      const response = await fetch(`${this.apiUrl}/api/verify-otp`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, otp })
      });
      return await response.json();
    } catch (error) {
      console.error('2FA Error:', error);
      throw error;
    }
  }
}

// Usage
const auth = new TwoFactorAuth();
await auth.sendOTP('user@example.com');
```

### Python
```python
"""
2FA Authentication Integration
Original System by Sumit Nawale
https://github.com/sumitnawale/2fa-system
"""

import requests

class TwoFactorAuth:
    def __init__(self, api_url='http://localhost:5000'):
        self.api_url = api_url
    
    def send_otp(self, email):
        """Send OTP to email address"""
        try:
            response = requests.post(
                f'{self.api_url}/api/send-otp',
                json={'email': email}
            )
            return response.json()
        except Exception as e:
            print(f'2FA Error: {e}')
            raise
    
    def verify_otp(self, email, otp):
        """Verify OTP for email"""
        try:
            response = requests.post(
                f'{self.api_url}/api/verify-otp',
                json={'email': email, 'otp': otp}
            )
            return response.json()
        except Exception as e:
            print(f'2FA Error: {e}')
            raise

# Usage
auth = TwoFactorAuth()
result = auth.send_otp('user@example.com')
```

### Node.js
```javascript
/*
 * 2FA Authentication Integration
 * Original System by Sumit Nawale
 * https://github.com/sumitnawale/2fa-system
 */

const axios = require('axios');

class TwoFactorAuth {
  constructor(apiUrl = 'http://localhost:5000') {
    this.apiUrl = apiUrl;
  }

  async sendOTP(email) {
    try {
      const response = await axios.post(`${this.apiUrl}/api/send-otp`, {
        email
      });
      return response.data;
    } catch (error) {
      console.error('2FA Error:', error.message);
      throw error;
    }
  }

  async verifyOTP(email, otp) {
    try {
      const response = await axios.post(`${this.apiUrl}/api/verify-otp`, {
        email,
        otp
      });
      return response.data;
    } catch (error) {
      console.error('2FA Error:', error.message);
      throw error;
    }
  }
}

// Usage
const auth = new TwoFactorAuth();
await auth.sendOTP('user@example.com');
```

---

## 🌍 Web Interface Usage

### Demo Interface
1. **Login**: Go to `http://localhost:5000`
2. **Credentials**: Use the username/password from your `.env` file
3. **OTP**: Check your email for the 6-digit code
4. **Verify**: Enter the OTP to complete authentication

### API Endpoints
```bash
# Send OTP
curl -X POST http://localhost:5000/api/send-otp \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com"}'

# Verify OTP
curl -X POST http://localhost:5000/api/verify-otp \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "otp": "123456"}'

# Health Check
curl http://localhost:5000/health
```

---

## 🚀 Production Deployment

### Security Checklist
- [ ] Change default credentials in `.env`
- [ ] Set strong `FLASK_SECRET_KEY`
- [ ] Set `FLASK_DEBUG=False`
- [ ] Configure proper CORS origins
- [ ] Use HTTPS in production

### Docker Deployment
```dockerfile
# Credit: 2FA System by Sumit Nawale
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

### Cloud Deployment
```bash
# For AWS, Azure, GCP
export FLASK_DEBUG=False
export FLASK_SECRET_KEY=your-production-secret
export SENDER_EMAIL=your-production-email
export SENDER_PASSWORD=your-production-password

# Start with production server
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

---

## 🔧 Troubleshooting

### Common Issues

#### 1. "Email not sending"
**Solution**: Check your Gmail app password setup
- Enable 2FA on your Gmail account
- Generate a new app password
- Use the 16-character password in `.env`

#### 2. "Invalid OTP"
**Solution**: 
- Check system time synchronization
- OTP expires in 5 minutes
- Ensure no spaces in OTP input

#### 3. "Rate limit exceeded"
**Solution**: 
- Wait 1 minute between OTP requests
- Check for automated requests
- Implement exponential backoff

### Debug Mode
```bash
# Enable for development only
FLASK_DEBUG=True python app.py
```

---

## 📞 Support & Contributing

### 🙏 Credit Requirements
When using this system, you **must**:

1. **Keep the original copyright notices** in all files
2. **Include credit** in your project's README or documentation
3. **Link back** to the original repository if possible
4. **Mention Sumit Nawale** as the original author

### Example Credit in Your Project:
```markdown
## Authentication
This project uses the 2FA Authentication System created by Sumit Nawale.
Original system: https://github.com/sumitnawale/2fa-system

### Features
- Secure OTP generation and verification
- Email-based authentication
- Rate limiting and security features
```

### 📧 Contact
For support, questions, or contributions regarding this 2FA system:
- **Original Author**: Sumit Nawale
- **System Version**: 2.1.0 Production Ready
- **Last Updated**: February 2026

---

## 📄 License & Copyright

**Copyright (c) 2026 Sumit Nawale. All rights reserved.**

This 2FA Authentication System was created and is maintained by Sumit Nawale. 
You are free to use this system in your projects provided you give proper 
credit to the original author as outlined above.

---

## 🎉 Thank You

Thank you for using the 2FA Authentication System created by **Sumit Nawale**. 
If you find this system helpful, please consider:

1. ⭐ Giving credit to Sumit Nawale in your project
2. 🐛 Reporting issues or suggesting improvements
3. 📢 Sharing this system with other developers

**Built with ❤️ by Sumit Nawale**  
*Security-focused developer creating robust authentication solutions*
