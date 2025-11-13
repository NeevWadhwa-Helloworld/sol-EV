# Sol-EV Quick Start Guide

## 🚀 Getting Started

### 1. Run the Server
```bash
cd fullstack
python manage.py runserver
```

### 2. Access the Website
Open your browser and go to: **http://127.0.0.1:8000/**

## 📋 Available Pages

| Page | URL | Description |
|------|-----|-------------|
| Home | http://127.0.0.1:8000/ | Main landing page |
| Login | http://127.0.0.1:8000/login/ | User login |
| Register | http://127.0.0.1:8000/register/ | New user registration |
| Forgot Password | http://127.0.0.1:8000/password-reset/ | Reset password via email |
| Admin Panel | http://127.0.0.1:8000/admin/ | Django admin (need superuser) |

## 🎨 Design Features

### Color Scheme (Matching Sol-EV Theme)
- Primary Orange: `#f7931e`
- Dark Blue: `#1c2732`
- Light Gray: `#f4f4f4`
- White: `#fff`

### Authentication Pages Include:
✅ Login page with username/password
✅ Registration page with full validation
✅ Forgot password functionality
✅ Password reset via email
✅ Success/error messages
✅ Responsive design
✅ Back to home links

## 🔐 What's Working

### Registration
- Username (unique)
- First Name
- Last Name
- Email (required)
- Password (with validation)
- Confirm Password
- Auto-login after registration

### Login
- Username authentication
- Password verification
- Session management
- Welcome message with user's name

### Logout
- Secure logout
- Session cleanup
- Redirect to home

### Password Reset
- Email-based reset
- Secure token generation
- New password confirmation
- Email sent to console (development mode)

## 💾 Database

All user data is automatically saved to `db.sqlite3`:
- Usernames
- Emails
- Hashed passwords (secure)
- First and last names
- Registration dates

## 🧪 Testing

### Create a Test User
1. Go to http://127.0.0.1:8000/register/
2. Fill in the form
3. Click "Register"
4. You'll be automatically logged in

### Test Login
1. Logout if logged in
2. Go to http://127.0.0.1:8000/login/
3. Enter your credentials
4. Click "Login"

### Test Password Reset
1. Go to http://127.0.0.1:8000/password-reset/
2. Enter your email
3. Check the terminal/console for the reset link
4. Click the link and set a new password

## 🎯 Next Steps

Ready to add more features! Tell me what you want next:
- User dashboard
- Booking system
- Charging station locations
- Payment integration
- User profile management
- Admin features
