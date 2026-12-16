from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from .models import User

# Register your models here.


class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff']
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('email',)}),
    )


admin.site.register(User, CustomUserAdmin)
