from rest_framework.viewsets import ModelViewSet

from .models import FuelRecord
from .serializers import FuelRecordSerializer


class FuelRecordViewSet(ModelViewSet):
    queryset = FuelRecord.objects.select_related("company", "vehicle", "driver").all()
    serializer_class = FuelRecordSerializer
