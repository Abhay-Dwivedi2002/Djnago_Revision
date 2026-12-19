from django.urls import path
from . import views


urlpatterns = [
    path( "students/", views.studentsView, name='studentsList' ),  #handle get and post
    path( "students/<int:pk>/", views.studentDetailView  ),  #handle GET ,PUT, DELETE
]
