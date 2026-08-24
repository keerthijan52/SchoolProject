from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Home(request):
    #return HttpResponse("<h1>This is  a home page</h1>")
     return render(request,'Home.html',{})
def product(request):
    return render(request,'product.html',{})
def service(request):
    #return HttpResponse("<h1>your service delevered</h1>")
    return render(request,'service.html',{})
def login(request):
    return render(request,'login.html',{})
