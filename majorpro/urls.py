from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('register/',views.register),
    path('login/',views.login),
    path('adminhome/',include("adminapp.urls")),
     path('clienthome/',include("clientapp.urls")),
     path('cahome/',include("caapp.urls")),
     path('forgotpassword/', views.forgotpassword),
    path('verificationform/', views.verificationform),
]
