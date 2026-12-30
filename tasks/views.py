

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello from your Django Quest app!")