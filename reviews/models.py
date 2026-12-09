
from django.db import models

from accounts.models import User
from curriculum.models import Course


class Review(models.Model):

    student = models.ForeignKey(User, on_delete=models.CASCADE)

    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    rating = models.IntegerField()

    feedback = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course}"