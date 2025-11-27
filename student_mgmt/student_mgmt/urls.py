from django.contrib import admin
from django.urls import path
from students import views

urlpatterns = [
    path('', views.home, name='home'),

    path('admin/', admin.site.urls),

    # Create
    path('add-student/', views.add_student, name='add-student'),

    # Read (List)
    path('students/', views.list_student, name='list-students'),

    # Update
    path('student/<int:id>/edit/', views.edit_student, name='edit-student'),

    # Delete
    path('student/<int:id>/delete/', views.delete_student, name='delete-student'),
]
