from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField


class About(models.Model):
	title = models.CharField(max_length=200, default='About Me')
	content = RichTextUploadingField(blank=True)
	image = models.ImageField(upload_to='about/', blank=True, null=True)

	def __str__(self):
		return self.title


class Hero(models.Model):
	name = models.CharField(max_length=200, default='Muhammad Mussab')
	subtitle = models.CharField(max_length=200, blank=True)
	intro = models.TextField(blank=True)
	image = models.ImageField(upload_to='hero/', blank=True, null=True)

	def __str__(self):
		return f"Hero: {self.name}"


class Project(models.Model):
	title = models.CharField(max_length=200)
	github_link = models.URLField(blank=True)
	image = models.ImageField(upload_to='projects/', blank=True, null=True)
	description = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.title

class Blogs(models.Model):
	title = models.CharField(max_length=200)
	image = models.ImageField(upload_to='projects/', blank=True, null=True)
	description = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.title


class ContactMessage(models.Model):
	name = models.CharField(max_length=200)
	email = models.EmailField()
	subject = models.CharField(max_length=255, blank=True)
	message = models.TextField()
	attachment = models.FileField(upload_to='contact_files/', blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.name} <{self.email}> - {self.subject or 'No subject'}"

