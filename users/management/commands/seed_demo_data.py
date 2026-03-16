from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from django.core.management.base import BaseCommand

from companies.models import Company
from drivers.models import Driver
from expenses.models import Expense
from fuel.models import FuelRecord
from locations.models import Location
from vehicles.models import Vehicle


class Command(BaseCommand):
    help = "Cria dados demo para desenvolvimento local."

    def handle(self, *args, **options):
        company, _ = Company.objects.get_or_create(
            document="12345678000199",
            defaults={
                "name": "Camara Cascudo Transportes",
                "trade_name": "Cascudo",
                "is_active": True,
            },
        )

        user_model = get_user_model()
        user, created = user_model.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@cascudo.local",
                "first_name": "Admin",
                "last_name": "Cascudo",
                "role": "ADMIN",
                "company": company,
                "is_staff": True,
                "is_superuser": True,
                "is_active": True,
            },
        )
        user.company = company
        user.role = "ADMIN"
        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.set_password("secret123")
        user.save()
        token, _ = Token.objects.get_or_create(user=user)

        driver_1, _ = Driver.objects.get_or_create(
            company=company,
            document="12345678900",
            defaults={
                "name": "Joao Silva",
                "phone": "84999999999",
                "is_active": True,
            },
        )
        driver_2, _ = Driver.objects.get_or_create(
            company=company,
            document="98765432100",
            defaults={
                "name": "Maria Souza",
                "phone": "84888888888",
                "is_active": True,
            },
        )

        vehicle_1, _ = Vehicle.objects.get_or_create(
            company=company,
            plate="ABC1D23",
            defaults={
                "model": "Sprinter",
                "brand": "Mercedes",
                "year": 2022,
                "type": "VAN",
                "fuel_tank_capacity": Decimal("80.00"),
                "current_km": Decimal("45231.50"),
                "is_active": True,
            },
        )
        vehicle_2, _ = Vehicle.objects.get_or_create(
            company=company,
            plate="QWE4R56",
            defaults={
                "model": "Daily",
                "brand": "Iveco",
                "year": 2021,
                "type": "CAMINHAO",
                "fuel_tank_capacity": Decimal("120.00"),
                "current_km": Decimal("78210.00"),
                "is_active": True,
            },
        )

        Location.objects.get_or_create(
            company=company,
            name="Filial Natal",
            defaults={
                "address": "Av. Principal, 100",
                "city": "Natal",
                "state": "RN",
            },
        )
        Location.objects.get_or_create(
            company=company,
            name="Base Mossoro",
            defaults={
                "address": "Rua do Transporte, 200",
                "city": "Mossoro",
                "state": "RN",
            },
        )

        FuelRecord.objects.get_or_create(
            company=company,
            vehicle=vehicle_1,
            driver=driver_1,
            date="2026-03-16",
            defaults={
                "fuel_type": "DIESEL",
                "quantity_liters": Decimal("45.50"),
                "total_value": Decimal("301.42"),
                "value_per_liter": Decimal("6.625"),
                "vehicle_km": Decimal("45800.00"),
                "notes": "Abastecimento no posto central",
            },
        )
        FuelRecord.objects.get_or_create(
            company=company,
            vehicle=vehicle_2,
            driver=driver_2,
            date="2026-03-15",
            defaults={
                "fuel_type": "DIESEL",
                "quantity_liters": Decimal("60.00"),
                "total_value": Decimal("402.00"),
                "value_per_liter": Decimal("6.700"),
                "vehicle_km": Decimal("78500.00"),
                "notes": "Abastecimento de viagem",
            },
        )

        Expense.objects.get_or_create(
            company=company,
            type_cost="MANUTENCAO",
            date="2026-03-16",
            vehicle=vehicle_1,
            driver=None,
            defaults={
                "value": Decimal("850.00"),
                "description": "Troca de oleo e filtros",
            },
        )
        Expense.objects.get_or_create(
            company=company,
            type_cost="PEDAGIO",
            date="2026-03-15",
            vehicle=vehicle_2,
            driver=driver_2,
            defaults={
                "value": Decimal("35.00"),
                "description": "Pedagio BR",
            },
        )

        if created:
            self.stdout.write(self.style.SUCCESS("Usuario demo criado com sucesso."))
        else:
            self.stdout.write(self.style.SUCCESS("Usuario demo atualizado com sucesso."))

        self.stdout.write("Credenciais:")
        self.stdout.write("username: admin")
        self.stdout.write("password: secret123")
        self.stdout.write(f"token: {token.key}")
        self.stdout.write(f"company_id: {company.id}")
