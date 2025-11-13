from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string

def send_welcome_email(user):
    """Send welcome email to newly registered or logged in user"""
    try:
        subject = 'Welcome to Sol-EV!'
        message = f"""
Hello {user.first_name or user.username},

Welcome to Sol-EV - Your Next Recharging Pre-Booked!

Thank you for joining our platform. We're excited to have you on board.

With Sol-EV, you can:
✓ Save time by booking your charging slot in advance
✓ Get guaranteed charging spots
✓ Receive exclusive offers and discounts

Start exploring charging stations near you and book your first slot today!

Best regards,
The Sol-EV Team

---
This is an automated message. Please do not reply to this email.
        """
        
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [user.email]
        
        result = send_mail(
            subject,
            message,
            from_email,
            recipient_list,
            fail_silently=False,
        )
        print(f"Welcome email sent to {user.email}: {result}")
        return True
    except Exception as e:
        print(f"Error sending welcome email to {user.email}: {e}")
        return False

def send_registration_email(user):
    """Send registration confirmation email"""
    try:
        subject = 'Registration Successful - Sol-EV'
        message = f"""
Hello {user.first_name or user.username},

Your registration with Sol-EV has been completed successfully!

Account Details:
- Username: {user.username}
- Email: {user.email}
- Name: {user.first_name} {user.last_name}

You can now login and start booking your charging slots.

Visit: http://127.0.0.1:8000/login/

Thank you for choosing Sol-EV!

Best regards,
The Sol-EV Team

---
This is an automated message. Please do not reply to this email.
        """
        
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [user.email]
        
        result = send_mail(
            subject,
            message,
            from_email,
            recipient_list,
            fail_silently=False,
        )
        print(f"Registration email sent to {user.email}: {result}")
        return True
    except Exception as e:
        print(f"Error sending registration email to {user.email}: {e}")
        return False

def send_login_notification(user):
    """Send login notification email"""
    try:
        subject = 'Login Notification - Sol-EV'
        message = f"""
Hello {user.first_name or user.username},

You have successfully logged into your Sol-EV account.

If this wasn't you, please reset your password immediately.

Best regards,
The Sol-EV Team

---
This is an automated message. Please do not reply to this email.
        """
        
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [user.email]
        
        result = send_mail(
            subject,
            message,
            from_email,
            recipient_list,
            fail_silently=False,
        )
        print(f"Login notification sent to {user.email}: {result}")
        return True
    except Exception as e:
        print(f"Error sending login notification to {user.email}: {e}")
        return False
