from django.urls import path
from RCB.views import *
name_app = 'everything'

urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain'),
    path('champion/',champion,name='champion'),
    path('mvp/',mvp,name='mvp',)
]