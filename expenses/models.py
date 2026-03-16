from django.db import models


class ExpenseType(models.TextChoices):
    PEDAGIO = "PEDAGIO", "Pedagio"
    MANUTENCAO = "MANUTENCAO", "Manutencao"
    DIARIA = "DIARIA", "Diaria"
    MULTA = "MULTA", "Multa"
    LAVAGEM = "LAVAGEM", "Lavagem"
    ALIMENTACAO = "ALIMENTACAO", "Alimentacao"
    OUTROS = "OUTROS", "Outros"


class Expense(models.Model):
    company = models.ForeignKey("companies.Company", on_delete=models.CASCADE, related_name="expenses")
    type_cost = models.CharField(max_length=20, choices=ExpenseType.choices, default=ExpenseType.OUTROS)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    vehicle = models.ForeignKey(
        "vehicles.Vehicle",
        on_delete=models.SET_NULL,
        related_name="expenses",
        null=True,
        blank=True,
    )
    driver = models.ForeignKey(
        "drivers.Driver",
        on_delete=models.SET_NULL,
        related_name="expenses",
        null=True,
        blank=True,
    )
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["-date", "-id"]
        verbose_name = "Custo"
        verbose_name_plural = "Custos"

    def __str__(self):
        return f"{self.get_type_cost_display()} - {self.date}"
