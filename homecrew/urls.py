from django.contrib import admin
from django.urls import path
from django.urls import include, path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home),
    path("account/", include("account.urls")),
    path("booking/", include("booking.urls")),
    path("catalog/", include("catalog.urls")),    
]