"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from myapp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("allcategory",views.all_category),
    path("addcategory",views.add_category),
    path("singlecategory/<int:id>",views.single_category),
    path("deletecategory/<int:id>",views.delete_category),
    path("updatecategory/<int:id>",views.update_category),
    path("allfood",views.all_food),
    path("singlefood/<int:id>",views.single_food),
    path("addfood",views.add_food),
    path("deletefood",views.delete_food),
    path("updatefood/<int:id>",views.update_food),
]
