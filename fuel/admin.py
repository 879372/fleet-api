from django.contrib import admin

from .models import FuelRecord


@admin.register(FuelRecord)
class FuelRecordAdmin(admin.ModelAdmin):
    list_display = ("date", "company", "vehicle", "driver", "fuel_type", "total_value")
    search_fields = ("vehicle__plate", "driver__name", "company__name")
    list_filter = ("company", "fuel_type", "date")
