from django.urls import path
from . import views

urlpatterns =[
    path('', views.cahome),
    path('logout2/',views.logout2),
    path('viewtask/',views.viewtask),
    path('updateprofile/',views.updateprofile),
]