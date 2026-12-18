# EstateHub — Django Real Estate Website

A starter full-stack real estate listing site built with Django, SQLite, Bootstrap 5 and Pillow.

## Features
- Responsive home page and property cards
- Property search by keyword, city, listing type, property type and maximum price
- Property detail pages with image and enquiry form
- User registration and login
- Authenticated owner dashboard to create, edit and delete owned listings
- Django admin for managing properties and enquiries
- Image upload support

## Requirements
- Python 3.10 or newer
- pip

## Run locally

### 1. Open a terminal in the project folder
```bash
cd EstateHub
```

### 2. Create and activate a virtual environment
Windows:
```powershell
py -m venv .venv
.venv\Scripts\activate
```
macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install packages
```bash
python -m pip install -r requirements.txt
```

### 4. Create database tables
```bash
python manage.py makemigrations properties
python manage.py migrate
```

### 5. Create an administrator
```bash
python manage.py createsuperuser
```

### 6. Start the development server
```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.
Admin: http://127.0.0.1:8000/admin/

## Add sample properties
1. Sign in at `/admin/` using your superuser.
2. Add a Property.
3. Set its owner to your admin user, enter a unique slug (for example `modern-villa-hyderabad`), upload an image, and tick **is published**.
4. To show it on the home page, tick **is featured** too.

Alternatively, register a normal account and add listings from `/dashboard/`.

## Important production checklist
This is a local development starter, not production-hardened. Before deployment:
- Set `DEBUG = False` and use a strong secret key from environment variables.
- Configure `ALLOWED_HOSTS`, HTTPS, secure cookies and CSRF trusted origins.
- Use PostgreSQL and managed media/object storage for production.
- Configure static file collection with `python manage.py collectstatic`.
- Add email delivery, spam protection/rate limiting for enquiries, tests, backups and monitoring.
- Review privacy, terms, property verification and user-upload moderation.

The hero image is loaded from Unsplash via CSS; replace it with a licensed image or your own asset before commercial use.
