from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees', views.EmployeeViewset, ) #basename='employee' for viewsets.Viewset

# for modelviewset we are not required to pass basename 

urlpatterns = [
    path( "students/", views.studentsView, name='studentsList' ),  #handle get and post
    path( "students/<int:pk>/", views.studentDetailView  ),  #handle GET ,PUT, DELETE

    # Class based Views URLs
    # path('employees/', views.Employees.as_view()),
    # path('employees/<int:pk>/', views.EmployeeDetail.as_view()),
    path('', include(router.urls))

]
