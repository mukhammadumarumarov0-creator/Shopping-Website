from django.urls import path
from .views import dashboard,shop_page

urlpatterns=[
    path("",dashboard),
    path("shop/",shop_page),
]