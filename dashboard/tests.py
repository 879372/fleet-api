from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from companies.models import Company
from drivers.models import Driver
from expenses.models import Expense
from fuel.models import FuelRecord
from vehicles.models import Vehicle


class DashboardViewTests(APITestCase):
    def setUp(self):
        self.company = Company.objects.create(name="Empresa 1", document="123")
        self.user = get_user_model().objects.create_user(
            username="admin",
            password="secret123",
            company=self.company,
        )
        self.vehicle = Vehicle.objects.create(
            company=self.company,
            plate="ABC1234",
            model="Sprinter",
            brand="Mercedes",
            year=2022,
            type="VAN",
            fuel_tank_capacity=Decimal("80.00"),
            current_km=Decimal("1000.00"),
            is_active=True,
        )
        self.driver = Driver.objects.create(
            company=self.company,
            name="Motorista",
            document="999",
            phone="84999999999",
            is_active=True,
        )
        FuelRecord.objects.create(
            company=self.company,
            vehicle=self.vehicle,
            driver=self.driver,
            date="2026-03-10",
            fuel_type="DIESEL",
            quantity_liters=Decimal("10.00"),
            total_value=Decimal("70.00"),
            value_per_liter=Decimal("7.000"),
            vehicle_km=Decimal("1100.00"),
            notes="Teste",
        )
        Expense.objects.create(
            company=self.company,
            type_cost="PEDAGIO",
            value=Decimal("25.00"),
            date="2026-03-11",
            vehicle=self.vehicle,
            driver=self.driver,
            description="Teste",
        )

    def test_dashboard_returns_summary(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/dashboard/", secure=True)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["summary"]["active_vehicles"], 1)
        self.assertEqual(response.data["summary"]["active_drivers"], 1)
        self.assertEqual(Decimal(response.data["summary"]["fuel_total_value"]), Decimal("70.00"))
        self.assertEqual(Decimal(response.data["summary"]["expenses_total_value"]), Decimal("25.00"))
