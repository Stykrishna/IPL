from django.urls import path 
from MI.views import *
name_app = 'something'

urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain'),
    path('champion/',champion,name='champion'),
    path('mvp/',mvp,name='mvp'),
    path('rohit/',rohit,name='rohit'),
]