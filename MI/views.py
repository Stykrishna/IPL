from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse('<h1>Hitman Rohit Sharama is the Captain of the MI</h1>')

def viceCaptain(request):
    return HttpResponse('<h1>Kiron Pollard is the VC of MI</h1>')

def champion(request):
    return HttpResponse('<h1>MI is the 5 times Champion of IPL in year 2013,2015,2017,2019,2020</h1>')

def mvp(request):
    return HttpResponse('<h1>Kiron Pollard is the MVP of MI</h1>')

def rohit(request):
    return HttpResponse('Rohit Sharma is the Opener Batter')

