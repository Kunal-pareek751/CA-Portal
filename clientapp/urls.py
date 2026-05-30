from django.urls import path
from . import views

urlpatterns =[
    path('', views.clienthome),
    path('logout2/',views.logout2),
    path('adddocument/',views.adddocument),
    path('viewsolution0/',views.viewsolution0),
    path('clienthome/downloadfile/<int:trno>/',views.downloadfile), 
]