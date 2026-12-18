from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("properties/", views.property_list, name="property_list"),
    path("property/<slug:slug>/", views.property_detail, name="property_detail"),
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("property/add/", views.property_create, name="property_create"),
    path("property/<slug:slug>/edit/", views.property_edit, name="property_edit"),
    path("property/<slug:slug>/delete/", views.property_delete, name="property_delete"),
]
