from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import TextToSpeechSerializer
from .utils import text_to_speech_save

class TextToSpeechAPIView(APIView):

    def post(self, request):
        serializer = TextToSpeechSerializer(data=request.data)

        if serializer.is_valid():
            username = serializer.validated_data["username"]
            text = serializer.validated_data["text"]

            # Call utility function
            path = text_to_speech_save(text, username)

            return Response({
                "message": "MP3 generated successfully!",
                "file_path": path
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
