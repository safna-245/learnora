from rest_framework import serializers
from modules.models import Module

from chapters.models import Lesson
from chapters.serializers import LessonSerializers

class ModuleSerializer(serializers.ModelSerializer):

    lessons = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Module
        fields = "__all__"
        read_only_fields = ["id", "module_number", "course","created_at", "updated_at"]

    def get_lessons(self,obj):

        lesson_objects = Lesson.objects.filter(module=obj)

        serializer_instance = LessonSerializers(lesson_objects,many=True)

        return serializer_instance.data