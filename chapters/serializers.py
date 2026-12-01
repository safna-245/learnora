from rest_framework import serializers

from chapters.models import Lesson

class LessonSerializers(serializers.ModelSerializer):

    class Meta:

        model = Lesson

        fields = "__all__"

        read_only_fields = ["id","order","created_at","updated_at","module"]