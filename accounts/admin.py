from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

from .forms import CustomUserCreationForm, CustomUserChangeForm

@admin.register(get_user_model())
class CustomUserAdmin(UserAdmin):
    model = get_user_model()
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    list_display = UserAdmin.list_display + ('is_staff', 'is_active', 'is_superuser')
    list_filter = UserAdmin.list_filter + ('is_staff', 'is_active', 'is_superuser')