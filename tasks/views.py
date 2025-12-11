from rest_framework import generics, permissions,filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Task
from .serializers import TaskSerializer, RegisterSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'owner']  # filter by status and owner
    search_fields = ['title', 'description']  # search
    ordering_fields = ['due_date']  # sort by due_date
    ordering = ['due_date']  # default ordering

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="Admin").exists() or user.is_superuser:
            return Task.objects.all()
        return Task.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj = super().get_object()
        user = self.request.user

        # Allow admin
        if user.groups.filter(name="Admin").exists():
            return obj
        
        # Allow owner only
        if obj.owner == user:
            return obj

        from rest_framework.exceptions import PermissionDenied
        raise PermissionDenied("Not allowed for this task")
