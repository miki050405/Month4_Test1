from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpRequest
from tasks.models import Category,Task
from tasks.form import TaskCreateForm, TaskForm, TaskUpdateForm
from datetime import date

# Create your views here.
def home(request):
    return render (request, "base.html")  

def tasks(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/tasks.html', context = {'tasks':tasks})

def finished_tasks(request):
    tasks = Task.objects.filter(is_finished = True)
    return render(request, 'tasks/finished_tasks.html', context = {'tasks':tasks})

def unfinished_tasks(request):
    tasks = Task.objects.filter(is_finished = False)
    return render(request, 'tasks/unfinished_tasks.html', context = {'tasks':tasks})

def create_task(request:HttpRequest):
    if request.method == "POST":
        form = TaskCreateForm(request.POST)

        if form.is_valid():
            cleaned_data = form.cleaned_data

            Task.objects.create(
                content=cleaned_data["content"],
                category_id=cleaned_data["category"],
                user=request.user,
            )

            return redirect("tasks")

        return render(request, "tasks/create_task.html", context={"error": form.errors})

    form = TaskForm()

    categories = Category.objects.all()

    return render(
        request,
        "tasks/create_task.html",
        context={"form": form, "categories": categories},
    )

def edit_task(request: HttpRequest, pk):
    task = get_object_or_404(Task, id=pk)
    categories = Category.objects.all()
    if request.method == "POST":
        form = TaskUpdateForm(request.POST)

        if form.is_valid():
            cleaned_data = form.cleaned_data

            task.content = cleaned_data["content"]            
            task.category_id = cleaned_data["category"]
            task.save()

            return redirect("tasks")
        return render(
            request,
            "tasks/edit_task.html",
            context={"task": task, "categories": categories, "errors": form.errors},
        )

    return render(
        request,
        "tasks/edit_task.html",
        context={"task": task, "categories": categories},
    )

def delete_task(request: HttpRequest, id):
    if request.method == "GET":
        tasks = get_object_or_404(Task, id=id)
        tasks.delete()
        return redirect("tasks")
    
def finish_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == "POST":
        if task.is_finished:
            task.is_finished = False
            task.finished_date = None
        else:
            task.is_finished = True
            task.finished_date = date.today()
        task.save()
    
    return redirect('tasks')