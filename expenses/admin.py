from django.contrib import admin

from .models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ("date", "company", "type_cost", "value", "vehicle", "driver")
    search_fields = ("company__name", "vehicle__plate", "driver__name", "description")
    list_filter = ("company", "type_cost", "date")

# Register your models here.
