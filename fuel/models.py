from django.db import models


class FuelType(models.TextChoices):
    GASOLINA = "GASOLINA", "Gasolina"
    ETANOL = "ETANOL", "Etanol"
    DIESEL = "DIESEL", "Diesel"
    GNV = "GNV", "GNV"
    FLEX = "FLEX", "Flex"
    OUTRO = "OUTRO", "Outro"


class FuelRecord(models.Model):
    company = models.ForeignKey("companies.Company", on_delete=models.CASCADE, related_name="fuel_records")
    vehicle = models.ForeignKey("vehicles.Vehicle", on_delete=models.CASCADE, related_name="fuel_records")
    driver = models.ForeignKey(
        "drivers.Driver",
        on_delete=models.SET_NULL,
        related_name="fuel_records",
        null=True,
        blank=True,
    )
    date = models.DateField()
    fuel_type = models.CharField(max_length=20, choices=FuelType.choices, default=FuelType.GASOLINA)
    quantity_liters = models.DecimalField(max_digits=10, decimal_places=2)
    total_value = models.DecimalField(max_digits=10, decimal_places=2)
    value_per_liter = models.DecimalField(max_digits=10, decimal_places=3)
    vehicle_km = models.DecimalField(max_digits=12, decimal_places=2)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-date", "-id"]
        verbose_name = "Abastecimento"
        verbose_name_plural = "Abastecimentos"

    def __str__(self):
        return f"{self.vehicle} - {self.date}"
