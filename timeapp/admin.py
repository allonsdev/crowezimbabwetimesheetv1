from django.contrib import admin
from .models import *
from .models import Project, Activity, Timesheet
from django.utils import timezone

from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User

admin.site.register(Project)
admin.site.register(Activity)
admin.site.register(Timesheet)

admin.site.register(Task)
admin.site.register(Event)
admin.site.register(Acceptance)
admin.site.register(ClientCode)
admin.site.register(OfficeCode)
admin.site.register(JobCode)

class EmployeeInline(admin.StackedInline):
    model = Employee
    can_delete = False
    verbose_name_plural = 'employee'

# Define a new User admin
class UserAdmin(BaseUserAdmin):
    inlines = (EmployeeInline,)

# Re-register UserAdmin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)