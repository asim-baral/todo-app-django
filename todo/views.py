from django.http import HttpResponse
from django.shortcuts import redirect, render
from .models import Task

# Create.
def submit_task(request):
    task_name = request.POST.get('task_name')
    description = request.POST.get('description')
    Task.objects.create(task_name=task_name, description=description)
    return redirect('home')

# Update.
def mark_done(request, task_id):
    task = Task.objects.get(id=task_id)
    if task is None:
        return redirect('home')
    task.is_completed = True
    task.save()
    return redirect('home')

def mark_open(request, task_id):
    task = Task.objects.get(id=task_id)
    if task is None:
        return redirect('home')
    task.is_completed = False
    task.save()
    return redirect('home')

def edit_task(request, task_id):
    if request.method == 'GET':
        task = Task.objects.get(id=task_id)
        if task is None:
            return redirect('home')
        return render(request, 'edit_task.html', {'task': task})
    
    if request.method == 'POST':
        task = Task.objects.get(id=task_id)
        if task is None:
            return redirect('home')
        if request.POST.get('task_name'):
            task.task_name = request.POST.get('task_name')
        if request.POST.get('description'):
            task.description = request.POST.get('description')
        if request.POST.get('due_date'):
            task.due_date = request.POST.get('due_date')
        if request.POST.get('is_completed'):
            task.is_completed = request.POST.get('is_completed') == 'on'
        task.save()
        return redirect('home')

# Delete.
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    if task is None:
        return redirect('home')
    task.delete()
    return redirect('home')