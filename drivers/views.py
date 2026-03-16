from rest_framework.viewsets import ModelViewSet

from .models import Driver
from .serializers import DriverSerializer


class DriverViewSet(ModelViewSet):
    queryset = Driver.objects.select_related("company").all()
    serializer_class = DriverSerializer
