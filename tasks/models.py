from django.db import models

from modules.models import Module

class Task(models.Model):

    module = models.ForeignKey(Module, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    file = models.FileField(upload_to="tasks/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title