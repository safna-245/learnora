from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions

from tasks.models import Task
from tasks.serializers import TaskSerializer

from modules.models import Module

from accounts.permissions import IsTrainerUser


from django.shortcuts import get_object_or_404

class TaskCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated,IsTrainerUser]

    def post(self, request, pk=None):

        module_object = get_object_or_404(Module, id=pk)

        if module_object.course.trainer == request.user:

            form_data = request.data

            serializer_instance = TaskSerializer(data=form_data)

            if serializer_instance.is_valid():
                serializer_instance.save(module=module_object)
                return Response(data=serializer_instance.data)

            else:
                return Response(data=serializer_instance.errors)

        else:
            return Response({"message": "You don't have permission to add tasks"})

        
class TaskListView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        qs = Task.objects.filter(module__id=pk)

        serializer_instance = TaskSerializer(qs, many=True)

        return Response(data=serializer_instance.data)

class TaskRetrieveView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        task_object = Task.objects.get(id=pk)

        serializer_instance = TaskSerializer(task_object)

        return Response(data=serializer_instance.data)
class TaskUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated, IsTrainerUser]

    def put(self, request, pk=None):

        task_object = Task.objects.get(id=pk)

        if task_object.module.course.trainer == request.user:

            form_data = request.data

            serializer_instance = TaskSerializer(task_object,data=form_data)

            if serializer_instance.is_valid():
                serializer_instance.save()
                return Response(data=serializer_instance.data)

            else:
                return Response(data=serializer_instance.errors)

        else:
            return Response({"message": "You don't have permission to update this task"})


class TaskDeleteView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated, IsTrainerUser]

    def delete(self, request, pk=None):

        task_object = get_object_or_404(Task, id=pk)

        if task_object.module.course.trainer == request.user:

            task_object.delete()

            return Response({"message": "Task deleted successfully"})

        else:
            return Response({"message": "You don't have permission to delete this task"},status=403)
