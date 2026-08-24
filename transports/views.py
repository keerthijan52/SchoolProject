from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.
def transports(request):
    #return HttpResponse("<h1>Transports</h1>")
    return render(request,'transports.html',{})