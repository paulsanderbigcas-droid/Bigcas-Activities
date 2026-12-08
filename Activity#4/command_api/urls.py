from django.urls import path
from . import views

urlpatterns = [
    path("", views.command_center_status, name="command_center_home"),
    path("status/", views.command_center_status, name="command_center_status"),
]