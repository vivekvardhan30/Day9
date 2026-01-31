from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    # return HttpResponse("Welcome to the Home Page!")
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'service.html')

def contact(request):
    return render(request, 'contact.html')
