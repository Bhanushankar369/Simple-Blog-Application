from django.db import models
from datetime import datetime

# Create your models here.
class Blog(models.Model):
    title = models.TextField(max_length=100)
    description = models.TextField()
    summary = models.TextField()
    
    def __str__(self):
        return self.title