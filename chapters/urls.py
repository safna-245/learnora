from django.urls import path
from chapters.views import LessonCreateView
from chapters.views import LessonRetrieveView
from chapters.views import LessonUpdateView
from chapters.views import LessonDeleteView

urlpatterns=[
    path("module/<int:pk>/lesson/", LessonCreateView.as_view()),
    path("<int:pk>/", LessonRetrieveView.as_view()),
    path("<int:pk>/update/", LessonUpdateView.as_view()),
    path("<int:pk>/delete/", LessonDeleteView.as_view()),
]