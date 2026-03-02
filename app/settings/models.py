from django.db import models

from django.db import models
from django.utils import timezone

class Settings(models.Model):
    key = models.SlugField(unique=True, max_length=100)  
    title = models.CharField(max_length=200)
    description = models.TextField()
    is_public = models.BooleanField(default=False)  
    updated_at = models.DateTimeField(auto_now=True)  

    def __str__(self):
        return f"{self.key} ({'public' if self.is_public else 'admin-only'})"
