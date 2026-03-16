from rest_framework.routers import SimpleRouter

from .views import FuelRecordViewSet

router = SimpleRouter()
router.register("fuel-records", FuelRecordViewSet, basename="fuel-record")

urlpatterns = router.urls
