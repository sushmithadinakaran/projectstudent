from django.urls import path
from studentapp import views

urlpatterns = [
    
    path("",views.studentlist,name="studentlist"),
    path("update/<id>",views.updatelist,name="updatelist"),
    path("delete/<int:id>",views.delete,name="delete"),
    path('add/',views.add,name="add"),
    path('searchstudent/',views.searchstudent,name="searchstudent")
]