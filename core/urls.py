from django.urls import path
from . import views

urlpatterns = [
    path("", views.control, name="control"),          # control page (A)
    path("display/", views.display, name="display"),  # display page (B)
]