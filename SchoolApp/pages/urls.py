from django.urls import path
from . import views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),

    path('students/', views.StudentListView.as_view(), name='students-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),

    path('employees/', views.EmployeeListView.as_view(), name='employees-list'),
    path('employees/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee-detail'),

    path('classes/', views.ClassListView.as_view(), name='classes-list'),
    path('classes/<int:pk>/', views.ClassDetailView.as_view(), name='class-detail'),

]
