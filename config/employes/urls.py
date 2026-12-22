from django.urls import path
from . import views

urlpatterns = [
    path('' , views.liste , name='liste'),
    path('ajouter/', views.ajouter, name='ajouter'),
    path('modifier/<int:id>/' , views.modifier , name='modifier'),
    path('supprimer/<int:id>/' , views.supprimer , name='supprimer'),
]