from django.conf import settings
from django.db import models

from academics.models import Course
from common.models import TimeStampedModel


class AttendanceSession(TimeStampedModel):
    class Status(models.TextChoices):
        SCHEDULED = "SCHEDULED", "Scheduled"
        ACTIVE = "ACTIVE", "Active"
        CLOSED = "CLOSED", "Closed"

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="attendance_sessions")
    conducted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="conducted_sessions",
    )
    session_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.SCHEDULED)

    class Meta:
        db_table = "attendance_session"
        ordering = ["-session_date", "-start_time"]

    def __str__(self):
        return f"{self.course.code} – {self.session_date}"


class AttendanceRecord(TimeStampedModel):
    class AttendanceStatus(models.TextChoices):
        PRESENT = "PRESENT", "Present"
        ABSENT = "ABSENT", "Absent"
        LATE = "LATE", "Late"

    session = models.ForeignKey(
        AttendanceSession, on_delete=models.CASCADE, related_name="records"
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="attendance_records"
    )
    status = models.CharField(
        max_length=10, choices=AttendanceStatus.choices, default=AttendanceStatus.ABSENT
    )
    marked_at = models.DateTimeField(auto_now_add=True)
    face_verified = models.BooleanField(default=False)
    remarks = models.CharField(max_length=255, blank=True)

    class Meta:
        db_table = "attendance_record"
        unique_together = ("session", "student")

    def __str__(self):
        return f"{self.student.email} – {self.session} – {self.status}"
