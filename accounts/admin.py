from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import costomuser


class costomuseradmin( UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {'fields': ('role',)}),
    )

    list_display=['username','email','role']
    list_filter=['role','is_staff']
admin.site.register(costomuser,costomuseradmin)