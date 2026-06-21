from django.urls import path
from .views import list_phone,detail_phone,created_phone,update_phone,delete_phone



urlpatterns =[
    path('list/',list_phone),
    path('detail/<int:pk>', detail_phone),
    path('created/', created_phone),
    path('update/<int:pk>', update_phone),
    path('delete/<int:pk>', delete_phone)

]