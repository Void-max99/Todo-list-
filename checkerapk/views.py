from django.shortcuts import render, redirect
from .models import Task


def index(request):
    todo = Task.objects.all()

    if request.method == 'POST':
        title = request.POST.get('item')
        desc = request.POST.get('desc')
        priority = request.POST.get('priority')

        Task.objects.create(
            title=title,
            desc=desc,
            priority=priority
        )

        return redirect('index')

    return render(request, 'index.html', {'todo': todo})
def delete(request, id):
    Task.objects.filter(id=id).delete()
    return redirect('index')
def edit(request, id):
    a = Task.objects.get(id=id)
    a.completed = not a.completed
    a.save()
    return redirect('index')