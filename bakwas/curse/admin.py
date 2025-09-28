# curse/admin.py

from django.contrib import admin
from .models import User, UserDetail
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

class CustomUserAdmin(BaseUserAdmin):
    model = User
    list_display = ('email', 'username', 'is_verified', 'is_staff')
    fieldsets = BaseUserAdmin.fieldsets + (
        (None, {'fields': ('is_verified', 'otp')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(UserDetail)
