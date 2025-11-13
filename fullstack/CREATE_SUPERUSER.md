# Create Superuser for Sol-EV

## 🔐 How to Create Admin Account

### Method 1: Interactive (Recommended)

Run this command in your terminal:

```bash
cd fullstack
python manage.py createsuperuser
```

You'll be prompted to enter:
1. **Username**: `admin` (or any username you want)
2. **Email**: `admin@solev.com` (or your email)
3. **Password**: Enter a strong password
4. **Password (again)**: Confirm the password

### Method 2: Quick Command

```bash
cd fullstack
python manage.py createsuperuser --username admin --email admin@solev.com
```

Then enter password when prompted.

## 🎯 Access Admin Panel

After creating superuser:

1. Start server: `python manage.py runserver`
2. Visit: **http://127.0.0.1:8000/admin/**
3. Login with your superuser credentials

## 📊 What You Can Do in Admin Panel

✅ View all registered users
✅ Edit user information
✅ Delete users
✅ Change passwords
✅ View user activity
✅ Manage permissions

## 🔍 View Database Users

In admin panel, click on:
- **Users** → See all registered users
- Click any user to edit their details
- See when they joined, last login, etc.

## 💡 Tips

- **Username**: Can't be changed after creation
- **Email**: Can be changed anytime
- **Password**: Use strong password for security
- **Superuser**: Has full access to everything

## ⚠️ Important

Keep your superuser credentials safe! This account has full control over:
- All user data
- Database
- Site settings
- Everything!

## 🧪 Test Superuser

1. Create superuser
2. Go to http://127.0.0.1:8000/admin/
3. Login
4. Click "Users" to see all registered users
5. You can now manage everything!
