from django.conf import settings
from django.db import models

from common.models import TimeStampedModel


class Department(TimeStampedModel):
    name = models.CharField(max_length=200, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "profiles_department"
        ordering = ["name"]

    def __str__(self):
        return self.name


class StudentProfile(TimeStampedModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile"
    )
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True, related_name="students"
    )
    student_id = models.CharField(max_length=50, unique=True)
    year_of_study = models.PositiveSmallIntegerField(null=True, blank=True)
    face_registered = models.BooleanField(default=False)

    class Meta:
        db_table = "profiles_student_profile"

    def __str__(self):
        return f"StudentProfile({self.user.email})"


class TeacherProfile(TimeStampedModel):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="teacher_profile"
    )
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True, related_name="teachers"
    )
    employee_id = models.CharField(max_length=50, unique=True)
    designation = models.CharField(max_length=100, blank=True)

    class Meta:
        db_table = "profiles_teacher_profile"

    def __str__(self):
        return f"TeacherProfile({self.user.email})"
