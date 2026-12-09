from django.urls import path

from reviews.views import ReviewCreateView
from reviews.views import ReviewListView
from reviews.views import ReviewRetrieveView
from reviews.views import ReviewUpdateView
from reviews.views import ReviewDeleteView
urlpatterns = [
    path("course/<int:pk>/review/", ReviewCreateView.as_view()),
    path("all/", ReviewListView.as_view()),
    path("<int:pk>/", ReviewRetrieveView.as_view()),
    path("<int:pk>/update/", ReviewUpdateView.as_view()),
    path("<int:pk>/delete/", ReviewDeleteView.as_view()),
]