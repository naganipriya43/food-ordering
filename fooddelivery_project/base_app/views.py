from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')
    
def menu(request):
    return render(request, 'menu.html')

def service(request):
    return render(request, 'service.html')

def shop(request):
    return render(request, 'shop.html')