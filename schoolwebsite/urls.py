from django.contrib import admin
from django.urls import path
from schoolwebsite import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index, name="Home"),
    path("Home/", views.Home, name="Home"),
    path("contact/", views.contact, name="contact"),
    path("feestructure/", views.FeeStructure, name="Feestructure"),
    path("erplogin/", views.studenterp, name="erplogin"),
    path("logged/", views.loggeduser, name="logged"),
    path("logout/", views.logoutuser, name="logged"),
    path("adminlogin/", views.adminlogin, name="adminlogin")
]