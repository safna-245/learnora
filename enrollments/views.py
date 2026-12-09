from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from curriculum.models import Course

from accounts.permissions import IsStudentUser,IsTrainerUser

from enrollments.serializers import EnrollmentSerializer
from  enrollments.models import Enrollment

class EnrollmentCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated,IsStudentUser]

    def post(self, request, pk=None):

        course_object = Course.objects.get(id=pk)

        serializer_instance = EnrollmentSerializer(data=request.data)

        if serializer_instance.is_valid():

            serializer_instance.save(student=request.user,course=course_object)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)

class EnrollmentListView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated, IsTrainerUser]

    def get(self, request):

        enrollment_objects = Enrollment.objects.filter(course__trainer=request.user)

        serializer_instance = EnrollmentSerializer(enrollment_objects, many=True)

        return Response(data=serializer_instance.data)

class EnrollmentRetrieveView(RetrieveAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsStudentUser]

    serializer_class = EnrollmentSerializer

    queryset = Enrollment.objects.all()

class EnrollmentUpdateView(UpdateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated, IsStudentUser]

    serializer_class = EnrollmentSerializer

    queryset = Enrollment.objects.all()

class EnrollmentDeleteView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, pk=None):

        enrollment_object = Enrollment.objects.get(id=pk)

        if request.user.role == "student":

            if enrollment_object.student == request.user:
                enrollment_object.delete()
                return Response({"message": "Enrollment deleted successfully"})

        elif request.user.role == "trainer":

            if enrollment_object.course.trainer == request.user:

                enrollment_object.delete()
                
                return Response({"message": "Enrollment deleted successfully"})

        return Response({"message": "You don't have permission to delete this enrollment"})