from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("<h1>Stack Overflow Clone – Starting Soon</h1>")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
]
