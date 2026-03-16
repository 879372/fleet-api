from rest_framework import serializers

from .models import Expense


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = "__all__"

    def validate(self, attrs):
        company = attrs.get("company") or getattr(self.instance, "company", None)
        vehicle = attrs.get("vehicle") if "vehicle" in attrs else getattr(self.instance, "vehicle", None)
        driver = attrs.get("driver") if "driver" in attrs else getattr(self.instance, "driver", None)

        if vehicle and company and vehicle.company_id != company.id:
            raise serializers.ValidationError({"vehicle": "O veiculo precisa pertencer a mesma empresa."})
        if driver and company and driver.company_id != company.id:
            raise serializers.ValidationError({"driver": "O motorista precisa pertencer a mesma empresa."})
        return attrs
