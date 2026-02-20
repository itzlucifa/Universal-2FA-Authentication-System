# Universal 2FA System by Sumit Nawale

**👨‍💻 Author:** Sumit Nawale  
**📅 Version:** 2.1.0 (Production Ready)  
**📧 Updated:** February 2026  
**⚠️ Important:** See [SETUP.md](SETUP.md) for complete setup guide and credit requirements

This project is a high-performance **Two-Factor Authentication (2FA) Microservice** designed and developed by **Sumit Nawale**. It provides a secure, language-agnostic way to add OTP verification to any application with enterprise-grade security features.

## 🚀 Quick Start

**⚡ 5-Minute Setup:**
1. Install: `pip install -r requirements.txt`
2. Configure: Copy `.env.example` to `.env` and add your Gmail credentials
3. Run: `python app.py`
4. Test: Open `http://localhost:5000`

**📖 For detailed setup instructions, see [SETUP.md](SETUP.md)**

## 🌟 Features

### 🔒 Security Features
- **Industry-standard TOTP** (RFC 6238) implementation
- **Rate limiting** to prevent abuse
- **Input validation** and sanitization
- **Session management** with timeouts
- **CORS protection** for API endpoints
- **Comprehensive logging** for monitoring
- **Environment-based configuration**

### 🚀 Functionality
- **Universal Compatibility**: Works with Python, Node.js, Java, PHP, Go, etc.
- **Multi-Client Support**: Handle authentication for multiple users simultaneously
- **Health Check Endpoint**: Monitor service status
- **Production-ready**: Proper error handling and security measures

## 🛠️ Setup & Installation

### 1. Prerequisites
- Python 3.8+
- Gmail Account (for sending OTPs)

### 2. Installation
```bash
# Clone the repository
git clone <repository-url>
cd two-factor-authentication-system-main

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Configure your `.env` file:
```bash
# Required - Email Configuration
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password  # Use App Password for Gmail
RECEIVER_EMAIL=receiver_email@gmail.com

# Security - Change in production!
FLASK_SECRET_KEY=your_unique_secret_key_here
APP_USERNAME=admin
APP_PASSWORD=your_secure_password

# Production settings
FLASK_DEBUG=False
PORT=5000

# CORS (optional)
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 4. Gmail Setup
1. Enable 2-factor authentication on your Gmail account
2. Generate an App Password:
   - Go to Google Account settings
   - Security → 2-Step Verification → App passwords
   - Generate a new app password for this application
3. Use the app password in `SENDER_PASSWORD`

### 5. Launching the Service
```bash
python app.py
```

The application will run on `http://127.0.0.1:5000`

## 🚀 Developer API Guide

### Authentication Flow
1. **Send OTP**: Request an OTP for an email address
2. **Verify OTP**: Submit the OTP to complete authentication

### API Endpoints

#### 1. Send OTP
**Endpoint:** `POST /api/send-otp`  
**Rate Limit:** 5 requests per minute

**Request Body:**
```json
{
  "email": "client@example.com"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "OTP sent successfully"
}
```

#### 2. Verify OTP
**Endpoint:** `POST /api/verify-otp`  
**Rate Limit:** 10 requests per minute

**Request Body:**
```json
{
  "email": "client@example.com",
  "otp": "123456"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "OTP verified successfully",
  "valid": true
}
```

#### 3. Health Check
**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-02-20T17:00:00.000000",
  "version": "2.1.0",
  "service": "2FA Authentication System"
}
```

## 📊 Monitoring & Logging

### Log Files
- **Application Logs**: `2fa_system.log`
- **Console Output**: Real-time logging

### Log Levels
- **INFO**: Successful operations, service startup
- **WARNING**: Failed attempts, rate limiting
- **ERROR**: System errors, configuration issues

### Security Monitoring
- Failed login attempts
- Invalid OTP submissions
- Rate limiting violations
- Email service errors

## 🔧 Configuration Options

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `SENDER_EMAIL` | Yes | - | Gmail address for sending OTPs |
| `SENDER_PASSWORD` | Yes | - | Gmail app password |
| `RECEIVER_EMAIL` | Yes | - | Default email for web demo |
| `FLASK_SECRET_KEY` | No | Random | Secret key for sessions |
| `FLASK_DEBUG` | No | False | Enable debug mode |
| `PORT` | No | 5000 | Server port |
| `CORS_ORIGINS` | No | * | Allowed CORS origins |
| `APP_USERNAME` | No | admin | Web interface username |
| `APP_PASSWORD` | No | secure123 | Web interface password |

## 🌐 Web Interface

Access the demo web interface at `http://127.0.0.1:5000`:

1. **Login Page**: Username/password authentication
2. **OTP Verification**: Enter the 6-digit code sent to email
3. **Success Page**: Authentication successful
4. **Logout**: Clear session and return to login

## 🔒 Security Features

### Rate Limiting
- **Send OTP**: 5 requests per minute per IP
- **Verify OTP**: 10 requests per minute per IP
- **Login**: 10 requests per minute per IP
- **Global**: 200 requests per day, 50 per hour per IP

### Session Management
- **Pending Session**: 10 minutes timeout
- **Authenticated Session**: 30 minutes timeout
- **Secure Session**: Uses Flask's secure session handling

### Input Validation
- **Email Format**: RFC 5322 compliant validation
- **OTP Format**: Exactly 6 digits
- **Input Sanitization**: Removes harmful characters

### Error Handling
- **Graceful Degradation**: User-friendly error messages
- **Comprehensive Logging**: All errors logged with context
- **Security Headers**: Proper HTTP security headers

## 🚀 Production Deployment

### Security Checklist
- [ ] Change default credentials
- [ ] Set strong `FLASK_SECRET_KEY`
- [ ] Configure proper email credentials
- [ ] Set `FLASK_DEBUG=False`
- [ ] Configure appropriate CORS origins
- [ ] Set up log rotation
- [ ] Monitor error logs
- [ ] Configure firewall rules

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

### Environment-Specific Configs
- **Development**: `FLASK_DEBUG=True`
- **Staging**: `FLASK_DEBUG=False`, test email
- **Production**: `FLASK_DEBUG=False`, real credentials, monitoring

## 📈 Performance

### Benchmarks
- **OTP Generation**: < 1ms
- **Email Delivery**: 2-5 seconds (Gmail SMTP)
- **OTP Verification**: < 1ms
- **Memory Usage**: ~50MB base

### Scalability
- **Horizontal Scaling**: Stateless design allows multiple instances
- **Load Balancing**: Health check endpoint enables load balancer integration
- **Rate Limiting**: Per-IP limits prevent abuse

## 🐛 Troubleshooting

### Common Issues

#### 1. Email Not Sending
**Problem**: OTP emails not delivered
**Solution**: 
- Check Gmail app password setup
- Verify email configuration
- Check logs for SMTP errors

#### 2. Invalid OTP
**Problem**: Correct OTP shows as invalid
**Solution**:
- Check system time synchronization
- Verify 5-minute window hasn't expired
- Check for leading/trailing spaces

#### 3. Rate Limiting
**Problem**: Too many requests error
**Solution**:
- Wait for rate limit to reset
- Check for automated requests
- Implement exponential backoff

### Debug Mode
Enable debug mode for development:
```bash
FLASK_DEBUG=True python app.py
```

**Warning**: Never use debug mode in production!

## 🤝 Integration Examples

### JavaScript/Node.js
```javascript
// Send OTP
const response = await fetch('/api/send-otp', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email: 'user@example.com' })
});

// Verify OTP
const verifyResponse = await fetch('/api/verify-otp', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ 
    email: 'user@example.com', 
    otp: '123456' 
  })
});
```

### Python
```python
import requests

# Send OTP
response = requests.post('http://localhost:5000/api/send-otp', 
                        json={'email': 'user@example.com'})

# Verify OTP
verify_response = requests.post('http://localhost:5000/api/verify-otp',
                               json={
                                   'email': 'user@example.com',
                                   'otp': '123456'
                               })
```

## 📝 Changelog

### v2.1.0 (February 2026)
- ✅ Added comprehensive security features
- ✅ Implemented rate limiting
- ✅ Added input validation and sanitization
- ✅ Enhanced error handling and logging
- ✅ Added health check endpoint
- ✅ CORS configuration
- ✅ Session timeout management
- ✅ Production-ready configuration

### v2.0.0
- Initial release with basic 2FA functionality

## 📄 License & Credit

**⚠️ IMPORTANT CREDIT REQUIREMENT:**
This 2FA Authentication System was created by **Sumit Nawale**. If you use this system in your project, you **must** provide proper credit to the original author.

📖 **See [CREDIT.md](CREDIT.md) for complete credit requirements and examples**

### Quick Credit Format:
```text
2FA Authentication System by Sumit Nawale
Original Author: Sumit Nawale
```

📋 **See [SETUP.md](SETUP.md) for detailed setup instructions and integration examples**

---

**Developed by Sumit Nawale.** All rights reserved.

For support or inquiries, please contact the author.

---

**⚠️ Security Notice**: This is a production-ready authentication system. Ensure proper security measures before deploying to production environments.

**🙏 Credit**: If you use this system, please give credit to **Sumit Nawale** as the original author.
