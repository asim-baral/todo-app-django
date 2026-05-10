# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render
from todo.models import Task

def home(request):
    all_tasks = Task.objects.all().order_by('-created_date')
    total_tasks = all_tasks.count()
    active_tasks = all_tasks.filter(is_completed=False).count()
    done_tasks = all_tasks.filter(is_completed=True).count()
    context = {
        'all_tasks': all_tasks,
        'total_tasks': total_tasks,
        'active_tasks': active_tasks,
        'done_tasks': done_tasks
    }
    return render(request, 'home.html', context)