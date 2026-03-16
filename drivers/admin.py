from django.contrib import admin

from .models import Driver


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "document", "phone", "is_active")
    search_fields = ("name", "document", "phone", "company__name")
    list_filter = ("company", "is_active")

# Register your models here.
