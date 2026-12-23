from django.contrib import admin
from django.urls import path
from fraude.views import index

urlpatterns = [
    path("", index),
    path("admin/", admin.site.urls),
]
