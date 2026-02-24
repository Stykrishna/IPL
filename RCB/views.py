from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse('<h1>Run Machine Kohli is the Captain of RCB</h1>')

def viceCaptain(request):
    return HttpResponse('<h1>Mr. 360 AB Develiars is the VC of RCB</h1>')

def champion(request):
    return HttpResponse('<h1>RCB is the Champion of IPL 2025</h1>')

def mvp(request):
    return HttpResponse('<h1>AB Develiars is MVP for RCB</h1>')