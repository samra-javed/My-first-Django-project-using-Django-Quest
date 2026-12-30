

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello from your Django Quest app!")
from django.shortcuts import render
from .models import Task

def task_list(request):
    tasks = Task.objects.all().order_by("-created_at")
    return render(request, "tasks/task_list.html", {"tasks": tasks})