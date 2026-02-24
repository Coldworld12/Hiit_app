from django.db import models

# Create your models here.

class Note(models.Model):
    title = models.CharField(max_length=200, null=False, blank=False)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.created_at.strftime("%Y-%m-%d %H:%M:%S") + " - " + self.title