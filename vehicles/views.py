from rest_framework.viewsets import ModelViewSet

from .models import Vehicle
from .serializers import VehicleSerializer


class VehicleViewSet(ModelViewSet):
    queryset = Vehicle.objects.select_related("company").all()
    serializer_class = VehicleSerializer
