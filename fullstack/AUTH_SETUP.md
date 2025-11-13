# Sol-EV Authentication System

## Features Implemented

### 1. User Registration
- Full name, username, email, and password
- Password validation (minimum 8 characters, not too common, etc.)
- Automatic login after registration
- Form validation with error messages

### 2. User Login
- Username and password authentication
- Error handling for invalid credentials
- Redirect to home page after successful login
- "Remember me" session handling

### 3. User Logout
- Secure logout functionality
- Success message after logout
- Redirect to home page

### 4. Password Reset (Forgot Password)
- Email-based password reset
- Secure token generation
- Password reset confirmation
- Complete password reset flow

### 5. Design
- Matches Sol-EV theme colors (orange #f7931e and dark blue #1c2732)
- Responsive design
- Clean and modern UI
- Consistent with main site design

## How to Use

### Setup
1. Run migrations (if not already done):
   ```
   python manage.py migrate
   ```

2. Start the development server:
   ```
   python manage.py runserver
   ```

### Access Points
- Home: http://127.0.0.1:8000/
- Login: http://127.0.0.1:8000/login/
- Register: http://127.0.0.1:8000/register/
- Password Reset: http://127.0.0.1:8000/password-reset/

### Testing Password Reset
Since we're using console email backend for development, password reset emails will appear in your terminal/console where the Django server is running.

### Database
All user data is saved in SQLite database (db.sqlite3):
- Passwords are hashed using Django's secure password hashing
- User information includes: username, email, first name, last name
- Authentication tokens for password reset

## Security Features
- CSRF protection on all forms
- Password hashing (PBKDF2 algorithm)
- Secure password reset tokens
- Session-based authentication
- Login required decorator for protected views

## Next Steps
You can now:
1. Create a superuser: `python manage.py createsuperuser`
2. Access admin panel: http://127.0.0.1:8000/admin/
3. Add more features like user profile, booking system, etc.
