from django.urls import path
from .views import TextToSpeechAPIView

urlpatterns = [
    path('text-to-speech/', TextToSpeechAPIView.as_view(), name='text-to-speech'),
]
