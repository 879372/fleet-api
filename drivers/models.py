from django.db import models


class Driver(models.Model):
    company = models.ForeignKey("companies.Company", on_delete=models.CASCADE, related_name="drivers")
    name = models.CharField(max_length=255)
    document = models.CharField(max_length=20)
    phone = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Motorista"
        verbose_name_plural = "Motoristas"
        constraints = [
            models.UniqueConstraint(fields=["company", "document"], name="unique_driver_document_per_company")
        ]

    def __str__(self):
        return self.name
