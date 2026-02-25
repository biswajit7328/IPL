from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse("<h1>Virat Kohli is the captain of RCB</h1>")
def vice(request):
    return HttpResponse("<h1>ABD is the vice captain of RCB</h1>")

