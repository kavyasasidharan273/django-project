from django.shortcuts import render
from .models import place
from .models import Team

# Create your views here.
def index(request):
    obj=place.objects.all()
    obj1=Team.objects.all()
    return render(request,'index.html',{'result':obj,'team':obj1})
