from django.urls import path
from . import views

urlpatterns = [
    path('', views.startseite, name='startseite'),
    path('team/', views.team, name='team'),
    path('galerie/', views.galerie , name='galerie'),
    path('kontakt/', views.kontakt, name='kontakt'),
    path('agbs/', views.agbs, name='agbs'),
    path('impressum/', views.impressum, name='impressum'),
    path('datenschutz/', views.datenschutz, name='datenschutz'),
]