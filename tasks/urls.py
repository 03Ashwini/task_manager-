from django.urls import path
from .views import RegisterView, TaskListCreateView, TaskDetailView

urlpatterns = [
    path('auth/register/', RegisterView.as_view()),
    path('tasks/', TaskListCreateView.as_view()),
    path('tasks/<int:pk>/', TaskDetailView.as_view()),
]
