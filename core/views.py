from django.shortcuts import render, redirect
from django.conf import settings
from django.core.mail import send_mail, EmailMessage
from django.contrib import messages

from .models import About, Project, ContactMessage,Blogs
from .forms import ContactForm


def portfolio(request):
    about = About.objects.first()
    hero = None
    try:
        from .models import Hero
        hero = Hero.objects.first()
    except Exception:
        hero = None

    projects = Project.objects.all().order_by('-created_at')
    blogs = Blogs.objects.all().order_by('-created_at')

    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            contact = form.save()
            # prepare email
            subject = contact.subject or f'New contact from {contact.name}'
            body = f"Name: {contact.name}\nEmail: {contact.email}\n\nMessage:\n{contact.message}"
            recipient = getattr(settings, 'CONTACT_FORM_RECIPIENT', None)

            try:
                if contact.attachment:
                    email = EmailMessage(subject=subject, body=body, to=[recipient])
                    contact.attachment.open('rb')
                    email.attach(contact.attachment.name, contact.attachment.read())
                    email.send(fail_silently=False)
                else:
                    send_mail(subject, body, getattr(settings, 'DEFAULT_FROM_EMAIL', None), [recipient], fail_silently=False)
            except Exception as e:
                # if sending fails, keep saved and inform admin via message
                messages.error(request, f"Message saved but sending email failed: {e}")
            else:
                messages.success(request, 'Message sent successfully.')

            return redirect('portfolio')
    else:
        form = ContactForm()

    context = {
        'about': about,
        'hero': hero,
        'projects': projects,
        'blogs': blogs,
        'form': form,
    }
    return render(request, 'core/portfolio.html', context)


# Create your views here.
