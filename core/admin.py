from django.contrib import admin
from .models import About, Project, ContactMessage,Blogs

from .models import Hero


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
	list_display = ('title',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
	list_display = ('title', 'github_link', 'created_at')
	search_fields = ('title', 'description')
 
 
@admin.register(Blogs)
class BlogsAdmin(admin.ModelAdmin):
	list_display = ('title', 'created_at')
	search_fields = ('title', 'description') 


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
	list_display = ('name', 'email', 'subject', 'created_at')
	readonly_fields = ('name', 'email', 'subject', 'message', 'attachment', 'created_at')
	ordering = ('-created_at',)


@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
	list_display = ('name', 'subtitle')
	search_fields = ('name',)
