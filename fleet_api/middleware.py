from django.http import HttpResponse
from django.conf import settings


class SimpleCORSMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method == "OPTIONS":
            response = HttpResponse(status=200)
        else:
            response = self.get_response(request)

        return self._add_cors_headers(request, response)

    def _add_cors_headers(self, request, response):
        origin = request.headers.get("Origin")
        allowed_origins = getattr(settings, "SIMPLE_CORS_ALLOWED_ORIGINS", [])
        allow_all = getattr(settings, "SIMPLE_CORS_ALLOW_ALL_ORIGINS", False)
        allow_credentials = getattr(settings, "SIMPLE_CORS_ALLOW_CREDENTIALS", True)

        if not origin:
            return response

        if allow_all:
            response["Access-Control-Allow-Origin"] = origin
        elif origin in allowed_origins:
            response["Access-Control-Allow-Origin"] = origin
        else:
            return response

        response["Vary"] = "Origin"
        response["Access-Control-Allow-Credentials"] = "true" if allow_credentials else "false"
        response["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
        response["Access-Control-Allow-Headers"] = (
            "Accept, Authorization, Content-Type, Origin, X-CSRFToken, X-Requested-With"
        )
        response["Access-Control-Expose-Headers"] = "Content-Type"
        return response
