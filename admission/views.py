from django.shortcuts import render
from django.http import HttpResponse
from admission.models import Admission

# Create your views here.
def home(request):
    # return HttpResponse("<h1>Hello World!</h1>")
    #return render(request, 'index.html',{})
    data = Admission.objects.all()
    res=render(request, 'index.html',{'admissiondata':data})
    return res

def products(request):
    # return HttpResponse("<h1>Product Page</h1>")
    return render(request, 'products.html',{})

def services(request):
    # return HttpResponse("<h1>Services available</h1>")
    return render(request, 'services.html',{})

def login(request):
    return render(request, 'login.html',{})