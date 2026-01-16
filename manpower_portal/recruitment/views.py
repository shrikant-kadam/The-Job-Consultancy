from django.shortcuts import render

# Create your views here.


def home(request):
    return render(request, 'recruitment/home.html')

def about(request):
    return render(request, 'recruitment/about.html')

def services(request):
    return render(request, 'recruitment/services.html')

def industries(request):
    return render(request, 'recruitment/industries.html')

def clients(request):
    return render(request, 'recruitment/clients.html')

def contact(request):
    return render(request, 'recruitment/contact.html')