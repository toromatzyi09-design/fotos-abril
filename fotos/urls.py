from django.urls import path

from . import views

urlpatterns = [
    path("<slug:slug>/", views.subir, name="subir"),
    path("<slug:slug>/subir/", views.recibir, name="recibir"),
    path("<slug:slug>/galeria/", views.galeria, name="galeria"),
    path("<slug:slug>/galeria/zip/", views.descargar_zip, name="zip"),
    path("<slug:slug>/galeria/qr.png", views.qr, name="qr"),
    path("<slug:slug>/f/<str:nombre>", views.archivo, name="archivo"),
    path("<slug:slug>/portada.jpg", views.portada, name="portada"),
    path("<slug:slug>/galeria/tarjeta/", views.tarjeta, name="tarjeta"),
]
