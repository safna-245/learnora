from django.urls import path

from tasks.views import TaskCreateView
from tasks.views import TaskListView
from tasks.views import TaskRetrieveView
from tasks.views import TaskUpdateView
from tasks.views import TaskDeleteView

urlpatterns = [
    path("module/<int:pk>/create/",TaskCreateView.as_view()),
    path("module/<int:pk>/all/",TaskListView.as_view()),
    path("module/<int:pk>/all/",TaskListView.as_view()),
    path("<int:pk>/", TaskRetrieveView.as_view()),
    path("<int:pk>/update/", TaskUpdateView.as_view()),
    path("<int:pk>/delete/", TaskDeleteView.as_view()),
]