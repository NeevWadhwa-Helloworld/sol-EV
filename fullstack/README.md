# Sol-EV Django Monorepo

## Project Structure
```
fullstack/
├── full/                    # Django app
├── fullstack/              # Django project settings
├── static/                 # Static files (CSS, JS, Images)
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/            # Upload your images here
├── templates/             # HTML templates
│   └── home.html
└── manage.py
```

## Setup Instructions

1. **Upload Images Manually**
   Place these images in `fullstack/static/images/`:
   - WhatsApp Image 2025-11-12 at 19.50.49_f3cf6995.jpg (logo)
   - solevbg.jpg (hero background)
   - sm.jpg (Saar Malhotra)
   - ma.jpg (Mehak Aggarwal)
   - ar.jpg (Ayushi Rai)
   - nw.jpg (Neev Wadhwa)

2. **Run Migrations**
   ```
   cd fullstack
   python manage.py migrate
   ```

3. **Run Development Server**
   ```
   python manage.py runserver
   ```

4. **Access the Site**
   Open browser: http://127.0.0.1:8000/

## What's Connected
- Frontend HTML/CSS from scratch folder integrated
- Django templates with static files
- URL routing configured
- Ready for backend development
