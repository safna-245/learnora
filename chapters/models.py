from django.db import models

from modules.models import Module

class Lesson(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    order = models.IntegerField()

    video_url = models.URLField(null=True, blank=True)

    module = models.ForeignKey(Module,on_delete=models.CASCADE,related_name="lessons")

    duration = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
    
        last_lesson_object = Lesson.objects.filter(module=self.module).last()

        if last_lesson_object:

            self.order = last_lesson_object.order + 1
        else:
            self.order = 1

        return super().save(*args, **kwargs)