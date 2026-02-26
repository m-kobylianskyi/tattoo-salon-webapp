from django.shortcuts import render
from .models import GalerieItem,SliderItem
from django.http import HttpResponse
from django.template import loader

def startseite(request):
    slideritems = SliderItem.objects.all()
    return render(request, 'startseite.html', {'slideritems' : slideritems})

def team(request):
    template = loader.get_template('team.html')
    return HttpResponse(template.render({}, request))

def galerie(request):
    galerieitems = GalerieItem.objects.all()
    return render(request, 'galerie.html', {'galerieitems': galerieitems})

def kontakt(request):
    template = loader.get_template('kontakt.html')
    return HttpResponse(template.render({}, request))

def agbs(request):
    template = loader.get_template('agbs.html')
    return HttpResponse(template.render({}, request))
def impressum(request):
    template = loader.get_template('agbs.html')
    return HttpResponse(template.render({}, request))
def datenschutz(request):
    template = loader.get_template('agbs.html')
    return HttpResponse(template.render({}, request))
