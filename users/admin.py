from django.contrib import admin

from users.models import BaseUser


@admin.register(BaseUser)
class BaseUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'phone', 'avatar', 'country',)
