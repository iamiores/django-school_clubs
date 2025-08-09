from django import forms
from .models import Student, Meeting, ActivityLog

class JoinClubForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'classroom']

class ActivityLogForm(forms.ModelForm):
    class Meta:
        model = ActivityLog
        fields=['task', 'completed']