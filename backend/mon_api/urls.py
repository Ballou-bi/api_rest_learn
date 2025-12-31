
from django.contrib import admin
from django.urls import include, path
# from django.shortcuts import redirect
from django.http import HttpResponse
urlpatterns = [
    #  path("", include("django_nextjs.urls")),
    path('', lambda request: HttpResponse( "Bienvenue sur mon API !")),
    path('admin/', admin.site.urls), 
    path("api/", include("api.urls")),
]
