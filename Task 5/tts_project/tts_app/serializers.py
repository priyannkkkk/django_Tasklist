from rest_framework import serializers

class TextToSpeechSerializer(serializers.Serializer):
    username = serializers.CharField()
    text = serializers.CharField()
