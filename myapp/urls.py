from django.urls import path
from  . import views
urlpatterns=[
    path('', views.index),
    path('h/', views.index),
    path('adp/', views.insertproduct),
    path('lst/', views.showtable),
    path('dms/<int:id>/', views.removeproduct),
    path('ems/<int:id>/', views.modifyproduct),
    path('delete/<int:id>/',views.removeproduct),
    path('edit/<int:id>/',views.modifyproduct),

    path('alur/',views.adminlistrequest),
    path('accur/<int:id>/',views.admintoolapprove),
    path('rejur/<int:id>/',views.admintoolreject),

    path('atisu/',views.admintoolsissue),
    path('isstool/<int:id>/',views.admintooldelivery),



    path('atret/',views.admintoolsreturn),
    path('rttool/<int:id>/',views.admingenerateinvoice),

    path('adrental/',views.adminrentalhistory),
    path('cpw/',views.changepassword),
    path('ur/',views.userregistration),
    path('log/', views.login),
    path('ap/', views.adminpage),
    path('up/', views.showuserpage),
    path('urr/<int:id>/',views.userrequest),
    path('sur/',views.userviewstatus),
    path('contact/',views.contact),
    path('about/',views.about),


]
