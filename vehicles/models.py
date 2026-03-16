from django.db import models


class VehicleType(models.TextChoices):
    CARRO = "CARRO", "Carro"
    MOTO = "MOTO", "Moto"
    CAMINHAO = "CAMINHAO", "Caminhao"
    VAN = "VAN", "Van"
    ONIBUS = "ONIBUS", "Onibus"
    OUTRO = "OUTRO", "Outro"


class Vehicle(models.Model):
    company = models.ForeignKey("companies.Company", on_delete=models.CASCADE, related_name="vehicles")
    plate = models.CharField(max_length=10)
    model = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    type = models.CharField(max_length=20, choices=VehicleType.choices, default=VehicleType.OUTRO)
    fuel_tank_capacity = models.DecimalField(max_digits=10, decimal_places=2)
    current_km = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["plate"]
        verbose_name = "Veiculo"
        verbose_name_plural = "Veiculos"
        constraints = [
            models.UniqueConstraint(fields=["company", "plate"], name="unique_vehicle_plate_per_company")
        ]

    def __str__(self):
        return f"{self.plate} - {self.brand} {self.model}"
