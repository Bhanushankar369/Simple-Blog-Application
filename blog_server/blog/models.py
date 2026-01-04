from django.db import models
from datetime import datetime

# Create your models here.
class Blog(models.Model):
    title = models.TextField()
    description = models.TextField()
    summary = models.TextField()
    
    creation_date = datetime.now()
    
    def __str__(self):
        return self.title