from multiprocessing import context

from django.shortcuts import render, HttpResponse
from django.http import HttpResponse, JsonResponse
from httpx import request

# Create your views here.
def hello_world(request):
    return HttpResponse('hello_world')

def hello(request):
    return HttpResponse("ch1 style='color: red;'")

def json_response(request):
    my_response = {
        "name": "John",
        "age": 30,
        "city": "New York"
    }
    return JsonResponse(my_response)


def templates_hello_world(request):
    context = { "name": "John",
        "students_id": 30,
        "message": "Hello, World!",
        "status": "Active"
    } 
    return render(request, 'index.html', context)
    
def hello_e(request):
        context = { }
        return render(request, 'secondhtml/hello.html',context)