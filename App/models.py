from django.db import models

class AudioFile(models.Model):
    file = models.FileField(upload_to="audio_files/")
    text = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Audio{self.id}"