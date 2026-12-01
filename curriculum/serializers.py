from rest_framework import serializers

from curriculum.models import Course

from modules.models import Module
from modules.serializers import ModuleSerializer

class CourseSerializer(serializers.ModelSerializer):

    modules = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Course

        fields = "__all__"

        read_only_fields = ["id","created_at","updated_at","trainer"]

    def get_modules(self,obj):

        module_objects = Module.objects.filter(course=obj)

        serializer_instance = ModuleSerializer(module_objects,many=True)

        return serializer_instance.data
