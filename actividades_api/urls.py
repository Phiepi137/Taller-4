from django.urls import path
from .views import ActividadesAPI

urlpatterns = [
    path('registro/', ActividadesAPI.as_view(), name='actividades_api'),
]