"""
URL configuration for Marina Stores.
"""
from django.urls import path, include
from django.contrib import admin

urlpatterns = [
        path("admin/", admin.site.urls),
        path(
            "api/v1/auth/",
            include("apps.accounts.urls"),
    ),
    ]
