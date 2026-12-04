from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    ordering = ('account_id',)
    list_display = ('account_id', 'email', 'first_name', 'last_name', 'is_staff', 'is_active')
    search_fields = ('account_id', 'email', 'first_name', 'last_name')
    fieldsets = (
        (None, {'fields': ('account_id', 'email', 'password')}),
        ('個人情報', {'fields': ('first_name', 'last_name', 'birth_date')}),
        ('権限', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('日付', {'fields': ('last_login',)}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('account_id', 'email', 'password1', 'password2'),
        }),
    )


admin.site.register(User, CustomUserAdmin)