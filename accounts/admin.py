from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Job Portal", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Job Portal", {"fields": ("role",)}),)
    list_display = ("username", "email", "role", "is_staff")
