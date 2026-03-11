from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('caiman/', views.caiman, name='caiman'),
    path('paloma/', views.paloma, name='paloma'),
]