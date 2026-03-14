import os
from django.db import models

# Create your models here.
class Photo(models.Model):
    image = models.ImageField(upload_to="photos/%Y/%m/%d/")
    uploaded_at =models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]
        indexes = [
            models.Index(fields=["-uploaded_at"]),
        ]
    
    def delete(self, *args, **kwargs):
        if self.image:
            if os.path.isfile(self.image.path):
                os.remove(self.image.path)
        super().delete(**args, **kwargs)
    
    def __str__(self):
        return f"Photo {self.id}"