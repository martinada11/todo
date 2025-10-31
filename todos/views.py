from rest_framework import generics # import DRF's generics to use in the classes

from .models import Todo
from .serializers import TodoSerializer

class ListTodo(generics.ListAPIView): # create a new view subclassing ListAPIView
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer

class DetailTodo(generics.RetrieveAPIView): # creaete a new view subclasing RetrieveAPIView
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
