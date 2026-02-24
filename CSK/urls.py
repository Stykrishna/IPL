from django.urls import path 
from CSK.views import *
app_name = 'anything'

urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain'),
    path('champion/',champion,name='champion'),
    path('mvp/',mvp,name='mvp'),
    path('dhoni/',dhoni, name='dhoni'),
]