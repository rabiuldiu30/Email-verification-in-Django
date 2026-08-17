from django.contrib import admin
from .models import *


class ProfileAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'auth_token', 'is_verified', 'created_at']
    
admin.site.register(Profile, ProfileAdmin)
