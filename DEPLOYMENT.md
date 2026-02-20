# Production Deployment Guide

## Gunicorn (Linux/Mac)
```bash
pip install gunicorn
gunicorn --bind 0.0.0.0:5000 --workers 4 app:app
```

## Waitress (Windows)
```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

## Docker Production
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt gunicorn
COPY . .
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

## Environment Variables for Production
```bash
export FLASK_DEBUG=False
export FLASK_SECRET_KEY=your-very-secure-secret-key-here
export SENDER_EMAIL=your-production-email@gmail.com
export SENDER_PASSWORD=your-secure-app-password
export RECEIVER_EMAIL=your-receiver@company.com
export PORT=5000
export CORS_ORIGINS=https://yourdomain.com,https://app.yourdomain.com
```
