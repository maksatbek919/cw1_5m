from django.core.cache import cache
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Task
from .serializers import TaskSerializer


class TaskListAPIView(APIView):
    """
    Обработка списка задач: GET (получить все) и POST (создать новую).
    """
    def get(self, request):
     
        cache_key = 'tasks_list_cache'
        cached_tasks = cache.get(cache_key)

        if cached_tasks is not None:
            return Response(cached_tasks, status=status.HTTP_200_OK)

       
        tasks = Task.objects.only('id', 'title', 'priority', 'is_completed').order_by('-created_at')
        
        
        serializer = TaskSerializer(tasks, many=True)
           

        cache.set(cache_key, serializer.data, timeout=60)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        
        serializer = TaskSerializer(data=request.data)
        
        if serializer.is_valid():
            
            serializer.save()
            
           
            cache.delete('tasks_list_cache')
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskDetailAPIView(APIView):
    """
    Обработка конкретной задачи: GET, PUT, PATCH, DELETE.
    """
    def get(self, request, id):
        task = get_object_or_404(Task, id=id)
        serializer = TaskSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, id):
        task = get_object_or_404(Task, id=id)
        
        serializer = TaskSerializer(task, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            cache.delete('tasks_list_cache')  
            return Response(serializer.data, status=status.HTTP_200_OK)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, id):
        task = get_object_or_404(Task, id=id)
        
        serializer = TaskSerializer(task, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            cache.delete('tasks_list_cache')  
            return Response(serializer.data, status=status.HTTP_200_OK)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        task = get_object_or_404(Task, id=id)
        task.delete()
        cache.delete('tasks_list_cache') 
        return Response(status=status.HTTP_204_NO_CONTENT)
