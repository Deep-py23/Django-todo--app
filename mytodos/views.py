from django.shortcuts import redirect, render, get_object_or_404
from .models import Task, Category
from .forms import TaskForm


def task_list(request):
    tasks= Task.objects.all()
    return render(request,'mytodos/task_list.html', {'tasks':tasks})


def add_task(request):
    if request.method=='POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ('task_list')
        
    else:
        form = TaskForm()      
    return render (request, 'mytodos/add_task.html', {'form':form})

def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'mytodos/update_task.html', {'form': form, 'task': task})

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'mytodos/delete_task.html', {'task': task})