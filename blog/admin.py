from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import BlogPost


# Register your models here.

@admin.register(BlogPost)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'content', 'preview',)
    search_fields = ('title', 'content',)
