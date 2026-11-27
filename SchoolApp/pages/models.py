from django.conf import settings
from django.contrib.auth.models import User
from django.db import models


# Create your models here.

class Class(models.Model):
    class_id = models.DecimalField(primary_key=True)
    class_name = models.CharField(unique=True, max_length=50)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)
    grade = models.ForeignKey('Grade', on_delete=models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'class'

    def __str__(self):
        return self.class_name


class Departments(models.Model):
    dept_id = models.DecimalField(primary_key=True)
    dept_name = models.CharField(max_length=100)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'departments'

    def __str__(self):
        return self.dept_name


class Employees(models.Model):
    emp_id = models.DecimalField(primary_key=True)
    f_name = models.CharField(max_length=50)
    l_name = models.CharField(max_length=50)
    emp_gendr = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    higher_date = models.DateField()
    phone = models.CharField(max_length=20)
    email = models.CharField(unique=True, max_length=100)
    emp_type = models.CharField(max_length=30)
    salary = models.DecimalField()
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    job = models.ForeignKey('Jobs', on_delete=models.DO_NOTHING)
    department = models.ForeignKey(Departments, on_delete=models.DO_NOTHING)
    national_id = models.CharField(max_length=200, blank=True, null=True)
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)
    nationality_id = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'employees'

    def __str__(self):
        return self.f_name + " " + self.l_name


class Grade(models.Model):
    grade_id = models.DecimalField(primary_key=True)
    grade_name = models.CharField(max_length=50)
    age = models.DecimalField()
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'grade'

    def __str__(self):
        return self.grade_name


class Jobs(models.Model):
    job_id = models.DecimalField(primary_key=True)
    job_name = models.CharField(max_length=100)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    min_salary = models.DecimalField(blank=True, null=True)
    max_salary = models.DecimalField(blank=True, null=True)
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)
    subject = models.ForeignKey('Subjects', on_delete=models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'jobs'

    def __str__(self):
        return self.job_name


class Parents(models.Model):
    parent_id = models.DecimalField(primary_key=True)
    father_name = models.CharField(max_length=50)
    mother_name = models.CharField(max_length=50)
    father_phone = models.CharField(max_length=20)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    father_nationality_id = models.CharField(max_length=20)
    profession = models.CharField(max_length=100)
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)
    mother_phone = models.CharField(max_length=200, blank=True, null=True)
    mother_nationality_id = models.BigIntegerField(blank=True, null=True)
    address1 = models.CharField(max_length=200, blank=True, null=True)
    address2 = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'parents'

    def __str__(self):
        return self.father_name


class Secadual(models.Model):
    id = models.DecimalField(primary_key=True)
    day = models.CharField(max_length=15)
    period_number = models.DecimalField()
    class_class = models.ForeignKey(Class, on_delete=models.DO_NOTHING)
    subjects_sub = models.ForeignKey('Subjects', on_delete=models.DO_NOTHING)
    employees_emp = models.ForeignKey('Employees', on_delete=models.DO_NOTHING)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'secadual'
        unique_together = (('class_class', 'day', 'period_number'), ('employees_emp', 'day', 'period_number'),)
    def __str__(self):
        return self.day



class StudentMarks(models.Model):
    std_mark_id = models.DecimalField(primary_key=True)
    std_id = models.ForeignKey('Students', on_delete=models.DO_NOTHING, blank=True, null=True, db_column="std_id")
    subject_id = models.ForeignKey('Subjects', on_delete=models.DO_NOTHING, blank=True, null=True, db_column="subject_id")
    final_result = models.DecimalField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True, db_column="created_date")
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="updated_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True, db_column="updated_date")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'student_marks'

    def __str__(self):
        return "StudentMarks"


class StudentTrx(models.Model):
    trx_id = models.DecimalField(primary_key=True)
    std_mark = models.ForeignKey('StudentMarks', on_delete=models.DO_NOTHING, blank=True, null=True, db_column="std_mark_id")
    std_id = models.ForeignKey('Students', on_delete=models.DO_NOTHING, blank=True, null=True, db_column="std_id")
    from_date = models.DateField(blank=True, null=True)
    to_date = models.DateField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True, db_column="created_date")
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="updated_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True, db_column="updated_date")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'student_trx'

    def __str__(self):
        return "StudentTrx"


class Students(models.Model):
    students_id = models.DecimalField(primary_key=True)
    f_name = models.CharField(max_length=50)
    l_name = models.CharField(max_length=50)
    stu_gendr = models.CharField(max_length=10)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    parents_parent = models.ForeignKey('Parents', on_delete=models.DO_NOTHING)
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)
    national_id = models.BigIntegerField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    class_field = models.ForeignKey('Class', on_delete=models.DO_NOTHING, db_column='class_id', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'students'

    def __str__(self):
        return self.f_name + " " + self.l_name


class Subjects(models.Model):
    sub_id = models.DecimalField(primary_key=True)
    sub_name = models.CharField(unique=True, max_length=100)
    creation_date = models.DateField(blank=True, null=True , auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="created_by")
    last_update_date = models.DateField(blank=True, null=True ,auto_now=True)
    last_update_by = models.ForeignKey(User, on_delete=models.DO_NOTHING, blank=True, null=True, related_name="+",db_column="last_update_by")
    attribute1 = models.CharField(max_length=200, blank=True, null=True)
    attribute2 = models.CharField(max_length=200, blank=True, null=True)
    attribute3 = models.CharField(max_length=200, blank=True, null=True)
    attribute4 = models.CharField(max_length=200, blank=True, null=True)
    attribute5 = models.CharField(max_length=200, blank=True, null=True)
    session_id = models.DecimalField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'subjects'

    def __str__(self):
        return self.sub_name