from django.urls import path
from . import views

urlpatterns = [
    path("", views.lounge_dashboard, name="home"),
    path("login/", views.member_login, name="login"),
    path("dashboard/", views.lounge_dashboard, name="lounge_dashboard"),
    path("logout/", views.member_logout, name="logout"),
]