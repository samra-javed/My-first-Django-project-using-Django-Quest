from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from .models import Task


def home(request):
    return HttpResponse("Hello from your Django Quest app!")


def task_list(request):
    tasks = Task.objects.all().order_by("-created_at")
    return render(request, "tasks/task_list.html", {"tasks": tasks})


def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, "tasks/task_detail.html", {"task": task})