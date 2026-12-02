from django.http import HttpResponse
from django.shortcuts import render

def core(request):
    return HttpResponse("""
    <h1> hi this is isa </h1>
    """)
def column(request):
    return render(request,"column.html")
def data(request):
    return render(request,"data.html")
def edit(request):
    return  render(request,"edit.html")
def fulldata(request):
    return render(request,"fulldata.html")
def index(request):
    return render(request,"index.html")