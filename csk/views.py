from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse("<h1>MS Dhoni is the captain of CSK</h1>")
def vice(request):
    return HttpResponse("<h1>Ravindra Jadeja is the vice captain of CSK</h1>")

