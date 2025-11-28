from django.urls import path
from .views import SignupView, LoginView, ProtectedView

urlpatterns = [
    path('signup/', SignupView.as_view()),
    path('login/', LoginView.as_view()),
    path('protected/', ProtectedView.as_view()),   # <-- REQUIRED
]
