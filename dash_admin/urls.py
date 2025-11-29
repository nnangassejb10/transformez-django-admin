from django.urls import path
from . import views

app_name = 'dash_admin'

urlpatterns = [
    path('', views.dashboard, name='dashboard')

]