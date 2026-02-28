from django.shortcuts import render
from .models import FarmItem

def home(request):
    items = FarmItem.objects.all()  
    return render(request, 'home.html', {'items': items})
