from django.contrib import admin

from .models import Location


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "city", "state")
    search_fields = ("name", "address", "city", "state", "company__name")
    list_filter = ("company", "state")
