from rest_framework.viewsets import ModelViewSet

from .models import Location
from .serializers import LocationSerializer


class LocationViewSet(ModelViewSet):
    queryset = Location.objects.select_related("company").all()
    serializer_class = LocationSerializer
