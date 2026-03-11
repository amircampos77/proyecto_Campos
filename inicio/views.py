from django.shortcuts import render
from django.http import HttpResponse
def inicio(request):
    return HttpResponse("Hola me llamo Rossel ")

# Create your views here.
def caiman(request):
    return HttpResponse("raaa")

def paloma(request):
    return HttpResponse("rru-rru")