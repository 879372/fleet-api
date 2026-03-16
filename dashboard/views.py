from decimal import Decimal

from django.db.models import Sum
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from drivers.models import Driver
from expenses.models import Expense
from expenses.serializers import ExpenseSerializer
from fuel.models import FuelRecord
from fuel.serializers import FuelRecordSerializer
from vehicles.models import Vehicle


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        company_id = request.query_params.get("company")
        start_date = request.query_params.get("start_date")
        end_date = request.query_params.get("end_date")

        if not company_id and request.user.company_id:
            company_id = str(request.user.company_id)

        vehicle_queryset = Vehicle.objects.all()
        driver_queryset = Driver.objects.all()
        fuel_queryset = FuelRecord.objects.select_related("vehicle", "driver", "company").all()
        expense_queryset = Expense.objects.select_related("vehicle", "driver", "company").all()

        if company_id:
            vehicle_queryset = vehicle_queryset.filter(company_id=company_id)
            driver_queryset = driver_queryset.filter(company_id=company_id)
            fuel_queryset = fuel_queryset.filter(company_id=company_id)
            expense_queryset = expense_queryset.filter(company_id=company_id)

        if start_date:
            fuel_queryset = fuel_queryset.filter(date__gte=start_date)
            expense_queryset = expense_queryset.filter(date__gte=start_date)

        if end_date:
            fuel_queryset = fuel_queryset.filter(date__lte=end_date)
            expense_queryset = expense_queryset.filter(date__lte=end_date)

        total_fuel_value = fuel_queryset.aggregate(total=Sum("total_value"))["total"] or Decimal("0")
        total_expense_value = expense_queryset.aggregate(total=Sum("value"))["total"] or Decimal("0")
        total_fleet_cost = total_fuel_value + total_expense_value

        expenses_by_type = {
            item["type_cost"]: item["total"] or Decimal("0")
            for item in expense_queryset.values("type_cost").annotate(total=Sum("value")).order_by("type_cost")
        }
        fuel_by_type = {
            item["fuel_type"]: item["total"] or Decimal("0")
            for item in fuel_queryset.values("fuel_type").annotate(total=Sum("total_value")).order_by("fuel_type")
        }

        payload = {
            "filters": {
                "company": int(company_id) if company_id else None,
                "start_date": start_date,
                "end_date": end_date,
            },
            "summary": {
                "active_vehicles": vehicle_queryset.filter(is_active=True).count(),
                "active_drivers": driver_queryset.filter(is_active=True).count(),
                "fuel_records_count": fuel_queryset.count(),
                "fuel_total_value": total_fuel_value,
                "expenses_count": expense_queryset.count(),
                "expenses_total_value": total_expense_value,
                "fleet_total_cost": total_fleet_cost,
            },
            "charts": {
                "expenses_by_type": expenses_by_type,
                "fuel_by_type": fuel_by_type,
            },
            "recent": {
                "fuel_records": FuelRecordSerializer(fuel_queryset.order_by("-date", "-id")[:5], many=True).data,
                "expenses": ExpenseSerializer(expense_queryset.order_by("-date", "-id")[:5], many=True).data,
            },
        }
        return Response(payload)
