from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return HttpResponse("It works!")

def about(request):
    return render(request, "about.html")
