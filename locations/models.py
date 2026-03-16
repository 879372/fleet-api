from django.db import models


class Location(models.Model):
    company = models.ForeignKey("companies.Company", on_delete=models.CASCADE, related_name="locations")
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=2)

    class Meta:
        ordering = ["name"]
        verbose_name = "Local"
        verbose_name_plural = "Locais"
        constraints = [
            models.UniqueConstraint(fields=["company", "name"], name="unique_location_name_per_company")
        ]

    def __str__(self):
        return f"{self.name} - {self.city}/{self.state}"
