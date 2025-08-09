from django.contrib import admin
from .models import Club, Mentor, Student, Meeting, ActivityLog

admin.site.register(Club)
admin.site.register(Mentor)
admin.site.register(Student)
admin.site.register(Meeting)
admin.site.register(ActivityLog)
