from django.http import JsonResponse

def home(request):
    return JsonResponse({"message": "Hello from Django!"})

def index(request):
    return JsonResponse({"message": "這是首頁"})
# Create your views here.
