from django.urls import path
from . import views
 


urlpatterns =[
    path('', views.adminhome),
    path('logout1/',views.logout1),
    path('userlist/',views.userlist),
    path('updatestatus/',views.updatestatus),
    path('deleteuser/',views.deleteuser),
    path('newdocumentlist/',views.newdocumentlist),
    path('addca/',views.addca),
    path('calist/',views.calist),
    path('taskassign/',views.taskassign),
    path('viewsolution/',views.viewsolution),
    path('sendfile/',views.sendfile),
    path('downloadfile/<int:trno>/',views.downloadfile),
]