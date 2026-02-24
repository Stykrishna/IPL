from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse('<h1>MS Dhoni is Captian of CSK</h1>')

def viceCaptain(request):
    return HttpResponse('<h1>Suresh Raina is the VC of CSK</h1>')

def champion(request):
    return HttpResponse('<h1>CSK is the 5 times Champion of IPL in year 2010,2011,2018,2021,2023</h1>')

def mvp(request):
    return HttpResponse('<h1>Suresh Raina is the all time MVP for CSK</h1>')

def dhoni(request):
    return HttpResponse('MS Dhoni is the Wicketkeeper Batter.')
