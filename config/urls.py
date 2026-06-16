from django.contrib import admin
from django.urls import path
from uyishi.views import uygavazifa

urlpatterns = [
    path('', uygavazifa),
    path('admin/', admin.site.urls),
]
