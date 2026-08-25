from django.shortcuts import render
from django.http import HttpResponse
from admition.models import Admition
# Create your views here.
def Home(request):
    #return HttpResponse("<h1>This is  a home page</h1>")
     #return render(request,'Home.html',{})
     data=Admition.objects.all()
     res=render(request,'Home.html',{'data':data})
     return res
def product(request):
    return render(request,'product.html',{})
def service(request):
    #return HttpResponse("<h1>your service delevered</h1>")
    return render(request,'service.html',{})
def login(request):
    return render(request,'login.html',{})
