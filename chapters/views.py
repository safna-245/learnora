from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from chapters.models import Lesson
from chapters.serializers import LessonSerializers
from chapters.permissions import IsLessonOwner

from modules.models import Module


class LessonCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsLessonOwner]

    def post(self, request,pk=None):

        module_id = pk
        
        module_object = get_object_or_404(Module, id=module_id)

        form_data = request.data

        serializer_instance = LessonSerializers(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(module=module_object)

            return Response(data=serializer_instance.data)

        else:
            return Response(data=serializer_instance.errors)

class LessonRetrieveView(RetrieveAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    serializer_class = LessonSerializers

    queryset = Lesson.objects.all()

class LessonUpdateView(UpdateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsLessonOwner]

    serializer_class = LessonSerializers

    queryset = Lesson.objects.all()
    
class LessonDeleteView(DestroyAPIView):
        authentication_classes = [authentication.TokenAuthentication]
        
        permission_classes = [permissions.IsAuthenticated,IsLessonOwner]

        serializer_class = LessonSerializers

        queryset = Lesson.objects.all()