# @ashuaanshu
from django.shortcuts import render
import speech_recognition as sr
from .models import AudioFile
from pydub import AudioSegment
import os

def home(request):
    text = ""
    if request.method == "POST":
        audio_file = request.FILES.get("audio")

        if audio_file:
            # save to database
            obj = AudioFile.objects.create(file=audio_file)
            audio_path = obj.file.path  # full path of uploaded file

            # convert to WAV if not already
            if not audio_path.lower().endswith(".wav"):
                sound = AudioSegment.from_file(audio_path)
                wav_path = audio_path.rsplit(".", 1)[0] + ".wav"
                sound.export(wav_path, format="wav")
            else:
                wav_path = audio_path

            # recognize speech
            recognizer = sr.Recognizer()
            with sr.AudioFile(wav_path) as source:
                audio_data = recognizer.record(source)
                try:
                    text = recognizer.recognize_google(audio_data)
                except sr.UnknownValueError:
                    text = "Sorry, could not understand the audio."
                except sr.RequestError:
                    text = "Speech recognition service not available right now."

            # Optional: delete converted file if needed
            if wav_path != audio_path and os.path.exists(wav_path):
                os.remove(wav_path)

    return render(request, "home.html", {"text": text})
