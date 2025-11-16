# Django Portfolio - Admin, Contact via Email, Projects & Blogs

This repository is a Django portfolio site. I made changes to allow management of the About section, Projects, Blogs and to send contact messages to your email (with attachment support).

What I changed

- Added models in `core.models`:
  - `About` — editable rich content and image
  - `Project` — title, github link, image and description
  - `ContactMessage` — stores contact submissions and optional attachments
- Added `ContactForm` in `core.forms` and wired contact form in `core.views.portfolio` to save messages and send an email to the recipient set in settings.
- Updated `core.views.portfolio` to provide `about`, `projects`, and `blogs` to the template.
- Made front-end `template/core/portfolio.html` dynamic and wired the contact form (multipart) to post to the same view.
- Enhanced `blogs.models` to use `RichTextUploadingField`, add `image` and `created_at`.
- Improved admin registrations for easy editing of About, Project, ContactMessage and Blogs.
- Added email configuration variables in `my_portfolio/settings.py` with safe defaults (console backend).

Important: CKEditor dependency

This project uses `django-ckeditor` for rich text fields. Install it in your environment:

```powershell
pip install django-ckeditor
```

Environment variables (recommended)

- `DJANGO_EMAIL_BACKEND` (optional): e.g. `django.core.mail.backends.smtp.EmailBackend`
- `DJANGO_EMAIL_HOST` - SMTP server (e.g. `smtp.gmail.com`)
- `DJANGO_EMAIL_PORT` - SMTP port (587 for TLS)
- `DJANGO_EMAIL_HOST_USER` - SMTP username
- `DJANGO_EMAIL_HOST_PASSWORD` - SMTP password
- `DJANGO_EMAIL_USE_TLS` - `True` or `False`
- `DJANGO_DEFAULT_FROM_EMAIL` - optional
- `CONTACT_FORM_RECIPIENT` - recipient email, defaults to `mmmussab4067@gmail.com`

Quick local steps

```powershell
# from project root (where manage.py is)
python -m pip install -r requirements.txt # if you have one, or at least install django and django-ckeditor
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Notes and next steps

- The code uses `RichTextUploadingField` which depends on `django-ckeditor` and proper `MEDIA_ROOT`/`MEDIA_URL` setup (already in settings).
- If you want emails to be sent for real, set the SMTP-related environment variables. For testing, default backend is console so messages appear in the runserver console.
- I did not add automated tests yet — I can add minimal unit tests for the contact form and admin flows if you want.

If you want, I can now:

- Run migrations and demonstrate locally (I can run commands here if you want me to),
- Add unit tests for contact form sending,
- Improve blog front-end list/detail pages,
- Add pagination for projects and blogs.
