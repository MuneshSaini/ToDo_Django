from django.shortcuts import render
from todo.models import Task

def home(request):
    task = Task.objects.filter(isCompleted = False).order_by('-updated_at')
    context = {
        'tasks': task
    }
    return render(request, 'home.html', context)