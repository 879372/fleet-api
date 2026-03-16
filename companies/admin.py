from django.contrib import admin

from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "trade_name", "document", "is_active")
    search_fields = ("name", "trade_name", "document")
    list_filter = ("is_active",)

# Register your models here.
