from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.
def profiles(request):
    #return HttpResponse("<h1>Profiles</h1>")
    return render(request,'profiles.html',{})
