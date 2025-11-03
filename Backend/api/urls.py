from django.urls import path
from . import views

urlpatterns = [
    path('api/hello/', views.home),
    path('', views.index),
]
