"""
URL configuration for majorproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include('schoolwebsite.urls')),
    path("Home/", include('schoolwebsite.urls')),
    path("contact/", include('schoolwebsite.urls')),
    path("feestructure/", include('schoolwebsite.urls')),
    path("erplogin/", include('schoolwebsite.urls')),
    path("logged/", include('schoolwebsite.urls')),
    path("logout/", include('schoolwebsite.urls')),
    path("adminlogin/", include('schoolwebsite.urls')),
    path("studentmarksheet/", include('schoolwebsite.urls'))

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
 