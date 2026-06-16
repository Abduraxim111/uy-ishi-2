from django.shortcuts import render

# Create your views here.
def uygavazifa(request):
    return render(request, 'index.html')