from django.contrib import admin
from .models import *

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('class_id','class_name','creation_date')
    search_fields = ('class_id',)

@admin.register(Departments)
class DepartmentsAdmin(admin.ModelAdmin):
    list_display = ('dept_id','dept_name','creation_date')
    search_fields = ('dept_id',)

@admin.register(Employees)
class EmployeesAdmin(admin.ModelAdmin):
    list_display = ('emp_id', 'f_name','email', 'creation_date')
    search_fields = ('emp_id',)

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('grade_id','grade_name','creation_date')
    search_fields = ('grade_id',)

@admin.register(Jobs)
class JobsAdmin(admin.ModelAdmin):
    list_display = ('job_id','job_name','creation_date')
    search_fields = ('job_id',)

@admin.register(Parents)
class ParentsAdmin(admin.ModelAdmin):
    list_display = ('parent_id','father_name','mother_name','creation_date')
    search_fields = ('parent_id',)

@admin.register(Secadual)
class SecadualAdmin(admin.ModelAdmin):
    list_display = ('id','day','period_number','creation_date')
    search_fields = ('sec_id',)

@admin.register(StudentMarks)
class StudentMarksAdmin(admin.ModelAdmin):
    list_display = ('std_mark_id','std_id','subject_id','final_result','creation_date')
    search_fields = ('std_mark_id',)

@admin.register(StudentTrx)
class StudentTrxAdmin(admin.ModelAdmin):
    list_display = ('trx_id','std_id','std_mark','creation_date')
    search_fields = ('trx_id',)

@admin.register(Students)
class StudentsAdmin(admin.ModelAdmin):
    list_display = ('students_id','f_name','l_name','stu_gendr','creation_date')
    search_fields = ('stu_gendr',)

@admin.register(Subjects)
class SubjectsAdmin(admin.ModelAdmin):
    list_display = ('sub_id','sub_name','creation_date')
    search_fields = ('sub_id',)