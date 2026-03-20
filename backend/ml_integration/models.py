from django.conf import settings
from django.db import models

from common.models import TimeStampedModel


class FaceEmbedding(TimeStampedModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="face_embedding",
    )
    embedding = models.JSONField(help_text="Facial feature vector stored as a JSON list of floats")
    image_path = models.CharField(max_length=500, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "ml_face_embedding"

    def __str__(self):
        return f"FaceEmbedding({self.user.email})"
