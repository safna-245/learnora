from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from accounts.permissions import IsStudentUser

from curriculum.models import Course

from reviews.models import Review
from reviews.serializers import ReviewSerializer

# Create your views here.
class ReviewCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated, IsStudentUser]

    def post(self, request, pk=None):

        course_object = Course.objects.get(id=pk)

        form_data = request.data

        serializer_instance = ReviewSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(student=request.user,course=course_object)

            return Response(data=serializer_instance.data)
        
        else:

            return Response(data=serializer_instance.errors)

class ReviewListView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        qs = Review.objects.all()

        serializer_instance = ReviewSerializer(qs, many=True)

        return Response(data=serializer_instance.data)

class ReviewRetrieveView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk=None):

        review_object = Review.objects.get(id=pk)

        serializer_instance = ReviewSerializer(review_object)

        return Response(data=serializer_instance.data)

class ReviewUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsStudentUser]

    def put(self, request, pk=None):

        instance = get_object_or_404(Review,id=pk,student=request.user)

        form_data = request.data

        serializer_instance = ReviewSerializer(instance, data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class ReviewDeleteView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated, IsStudentUser]

    def delete(self, request, pk=None):

        instance = get_object_or_404(Review,id=pk,student=request.user)

        instance.delete()

        return Response({"message": "Review deleted successfully"})
    