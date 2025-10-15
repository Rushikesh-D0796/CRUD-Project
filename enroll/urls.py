from django.urls import path
from .views import Home, Add_Student, Delete_Student, EditStudent
from . import views 

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('add-Student/', Add_Student.as_view(), name='add_student'), 
    path('delete-student/<int:id>/', views.Delete_Student.as_view(), name='delete-student'),
    path('edit-student/<int:id>/', EditStudent.as_view(), name='edit_student'),

]

