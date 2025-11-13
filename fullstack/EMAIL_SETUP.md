# Email Configuration Guide for Sol-EV

## 📧 Email Features

Your Sol-EV application now sends emails for:
1. **Registration Confirmation** - When a new user registers
2. **Login Notification** - When a user logs in
3. **Password Reset** - When a user requests password reset

## 🔧 How to Configure SMTP

### Step 1: Get Gmail App Password (Recommended)

1. Go to your Google Account: https://myaccount.google.com/
2. Click on "Security" in the left sidebar
3. Enable "2-Step Verification" if not already enabled
4. After enabling 2FA, go back to Security
5. Click on "App passwords" (you'll see this only after enabling 2FA)
6. Select "Mail" and "Other (Custom name)"
7. Enter "Sol-EV Django App"
8. Click "Generate"
9. Copy the 16-character password (it will look like: xxxx xxxx xxxx xxxx)

### Step 2: Update Django Settings

Open `fullstack/fullstack/settings.py` and find this section:

```python
# Email settings - SMTP Configuration
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = ''  # TODO: Add your email here
EMAIL_HOST_PASSWORD = ''  # TODO: Add your app password here
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

Update it to:

```python
# Email settings - SMTP Configuration
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'  # Your Gmail address
EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'  # Your 16-char app password
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

### Step 3: Test Email Sending

1. Restart your Django server
2. Register a new user or login
3. Check the email inbox

## 🔒 Security Best Practices

### Option 1: Environment Variables (Recommended for Production)

Create a `.env` file in your project root:

```
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

Then update `settings.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')
```

Install python-dotenv:
```bash
pip install python-dotenv
```

### Option 2: Keep in settings.py (Development Only)

For development, you can keep credentials in settings.py, but:
- ⚠️ Never commit settings.py with real credentials to Git
- ⚠️ Add settings.py to .gitignore if it contains credentials

## 📮 Other Email Providers

### Using Outlook/Hotmail
```python
EMAIL_HOST = 'smtp-mail.outlook.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@outlook.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

### Using Yahoo
```python
EMAIL_HOST = 'smtp.mail.yahoo.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@yahoo.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Using Custom SMTP Server
```python
EMAIL_HOST = 'smtp.yourdomain.com'
EMAIL_PORT = 587  # or 465 for SSL
EMAIL_USE_TLS = True  # or EMAIL_USE_SSL = True
EMAIL_HOST_USER = 'noreply@yourdomain.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

## 🧪 Testing Without Real Email

If you haven't configured SMTP yet, emails will be printed to the console where Django is running. This is perfect for testing!

The app automatically falls back to console backend if `EMAIL_HOST_USER` is empty.

## 📝 Email Templates

Email templates are located in:
- `fullstack/full/email_utils.py` - Email sending functions
- `fullstack/templates/auth/password_reset_email.html` - Password reset email template

You can customize these templates to match your branding!

## ✅ Verification Checklist

- [ ] Gmail App Password generated
- [ ] EMAIL_HOST_USER configured in settings.py
- [ ] EMAIL_HOST_PASSWORD configured in settings.py
- [ ] Django server restarted
- [ ] Test registration email
- [ ] Test login notification email
- [ ] Test password reset email

## 🐛 Troubleshooting

### Emails not sending?
1. Check console for error messages
2. Verify app password is correct (no spaces)
3. Ensure 2FA is enabled on Gmail
4. Check spam folder
5. Verify EMAIL_HOST_USER is correct

### "SMTPAuthenticationError"?
- Your app password is incorrect
- 2FA is not enabled
- Using regular password instead of app password

### Emails going to spam?
- This is normal for development
- In production, configure SPF, DKIM, and DMARC records
- Use a professional email service like SendGrid or AWS SES

## 🚀 Ready for Production?

For production, consider using:
- **SendGrid** - Free tier: 100 emails/day
- **AWS SES** - Very cheap, reliable
- **Mailgun** - Good free tier
- **Postmark** - Excellent deliverability

These services provide better deliverability and analytics than Gmail SMTP.
