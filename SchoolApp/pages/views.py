from django.views.generic.base import TemplateView
from django.views.generic import ListView, DetailView

from .models import *


# Create your views here.

class DashboardView(TemplateView):
    template_name = 'Dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['stats'] = [
            {'label': 'Students', 'count': Students.objects.count(), 'icon': 'bi-people','url': 'students-list', 'color': 'primary'},
            {'label': 'Employees', 'count': Employees.objects.count(), 'icon': 'bi-person-badge','url': 'employees-list', 'color': 'success'},
            {'label': 'Classes', 'count': Class.objects.count(), 'icon': 'bi-door-open','url': 'classes-list', 'color': 'info'},
        ]
        return context


class StudentListView(ListView):
    model = Students
    template_name = 'pages/student_list.html'
    context_object_name = 'students'
    ordering = ['students_id']
    paginate_by = 10


class StudentDetailView(DetailView):
    model = Students
    template_name = 'pages/student_detail.html'
    context_object_name = 'student'


class EmployeeListView(ListView):
    model = Employees
    template_name = 'pages/employee_list.html'
    context_object_name = 'employees'
    ordering = ['emp_id']


class EmployeeDetailView(DetailView):
    model = Employees
    template_name = 'pages/employee_detail.html'
    context_object_name = 'employee'


class ClassListView(ListView):
    model = Class
    template_name = 'pages/class_list.html'
    context_object_name = 'classes'
    ordering = ['class_id']


class ClassDetailView(DetailView):
    model = Class
    template_name = 'pages/class_detail.html'
    context_object_name = 'class_obj'
