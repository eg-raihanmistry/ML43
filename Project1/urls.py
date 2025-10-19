from django.contrib import admin
from django.urls import path
from .views import *

# path(url, view_function, url_name)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name="home"),
    path('about/', about, name="about"),
    path('contact/', contact, name="contact"),
]
