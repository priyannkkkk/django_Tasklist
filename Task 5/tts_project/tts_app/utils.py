from gtts import gTTS
import os
from django.conf import settings

def text_to_speech_save(text, username):
    """
    Convert text to speech using gTTS and save inside:
    media/user_audio/<username>/<username>_speech.mp3
    """

    # Base folder inside /media
    base_folder = os.path.join(settings.MEDIA_ROOT, "user_audio")

    # Create base folder if not exists
    os.makedirs(base_folder, exist_ok=True)

    # Create user folder inside /media/user_audio
    user_folder = os.path.join(base_folder, username)
    os.makedirs(user_folder, exist_ok=True)

    # File path
    file_path = os.path.join(user_folder, f"{username}_speech.mp3")

    # Create speech
    tts = gTTS(text=text, lang='en')
    tts.save(file_path)

    return file_path
