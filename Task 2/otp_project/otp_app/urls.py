from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path("api/generate/", views.api_generate_otp, name="api_generate"),
    path("api/verify/", views.api_verify_otp, name="api_verify"),
    # Web pages
    path("otp/", views.web_request_otp, name="web_request"),
    path("otp/verify/", views.web_verify_otp, name="web_verify"),
]

