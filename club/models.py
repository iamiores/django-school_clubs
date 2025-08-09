from django.db import models
from django.contrib.auth.models import User

class Club(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name


class Mentor(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    specialty = models.CharField(max_length=100, blank=True)
    clubs = models.ManyToManyField(Club, related_name='mentors')

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile', null=True, blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    classroom = models.CharField(max_length=10)
    clubs = models.ManyToManyField(Club, related_name='students', blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    

class Meeting(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='meetings')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    location = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.club.name} - {self.date}"
    

class ActivityLog(models.Model):
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name='activities')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='activity_logs')
    task = models.TextField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student} - {self.meeting}"