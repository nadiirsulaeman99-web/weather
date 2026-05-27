from django.urls import path
from . import views

app_name = 'weather_app'

urlpatterns = [
    path('', views.home, name='Home'),
    path('savedata', views.savedata, name='save')
]