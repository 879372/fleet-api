from django.contrib import admin

from .models import Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("plate", "company", "brand", "model", "year", "type", "is_active")
    search_fields = ("plate", "brand", "model", "company__name")
    list_filter = ("company", "type", "is_active")

# Register your models here.
