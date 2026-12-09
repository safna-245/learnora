from django.urls import path

from enrollments.views import EnrollmentCreateView
from enrollments.views import EnrollmentListView
from enrollments.views import EnrollmentRetrieveView
from enrollments.views import EnrollmentUpdateView
from enrollments.views import EnrollmentDeleteView

urlpatterns = [
    path("course/<int:pk>/enroll/", EnrollmentCreateView.as_view()),
    path("enrolls/", EnrollmentListView.as_view()),
    path("<int:pk>/", EnrollmentRetrieveView.as_view()),
    path("<int:pk>/update/", EnrollmentUpdateView.as_view()),
    path("<int:pk>/delete/", EnrollmentDeleteView.as_view()),
]