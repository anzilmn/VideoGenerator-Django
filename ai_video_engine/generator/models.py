from django.db import models

class VideoProject(models.Model):
    prompt = models.TextField()
    video_file = models.FileField(upload_to='exported_videos/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.prompt[:30]