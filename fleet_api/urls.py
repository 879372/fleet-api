from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("users.urls")),
    path("api/", include("dashboard.urls")),
    path("api/", include("companies.urls")),
    path("api/", include("drivers.urls")),
    path("api/", include("vehicles.urls")),
    path("api/", include("locations.urls")),
    path("api/", include("fuel.urls")),
    path("api/", include("expenses.urls")),
]
