from rest_framework import serializers

from .models import Vehicle


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = "__all__"

    def validate_year(self, value):
        if value < 1900:
            raise serializers.ValidationError("Informe um ano valido.")
        return value
