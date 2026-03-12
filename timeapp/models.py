from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.db.models.signals import pre_save
from .models import *
from datetime import date
from django.utils.translation import gettext as _

class Task(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    code = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)
    complete = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        order_with_respect_to = 'user'

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)
    charge_out_rate = models.DecimalField(max_digits=20, decimal_places=2)
    level = models.CharField(max_length=100)
    
    



def validate_start_time(value):
    """
    Validate that a Entry should have a starting date & time in present
    or Future (with 5 Minute negotation)
    """
    if value < timezone.now() - timedelta(minutes=2):
        raise ValidationError(
            "Starting Time should be in present or Future")


def validate_end_time(value):
    """
    Validate that a Entry should have a ending less than 6 months
    """
    print("validating end time")
    if value > timezone.now() + timedelta(days=31*6):
        raise ValidationError(
            "Ending Time should be less than 6 months")


class Project(models.Model):
    """
    Represent different type of the Project like Android App,
    Web App, etc..
    """
    name = models.CharField(max_length=255)
    users = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name='user_engage_projects')
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Activity(models.Model):
    """
   All activities
    """
    charge = models.CharField(max_length=200)
    code = models.CharField(
        max_length=255)
    job_code=models.CharField(max_length=255)
    date=models.DateTimeField(auto_now_add=True)
    description = models.TextField(null=True, blank=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    client = models.CharField(max_length=200)
    CHOICES = (
        ('Work In Progress', 'Work In Progress'),
        ('Completed', 'Completed'),
       
    )
    activity_status = models.CharField(max_length=300, choices = CHOICES) 
  


    class Meta:
        verbose_name_plural = "Activities"

    def __str__(self):
        return self.code + " - " + str(self.user)


class  Acceptance(models.Model):
    date=models.DateField(auto_now_add=True)
    comment=models.TextField(null=True, blank=True)
    CHOICES = (
        ('Accepted', 'Accepted'),
        ('Rejected', 'Rejected'),
       
    )
    acceptance_status = models.CharField(max_length=300, choices = CHOICES)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    
    def __str__(self):
        return str(self.user) + " - " + str(self.acceptance_status) + " - " + str(self.date)

class ClientCode(models.Model):
    code=models.CharField(max_length=255)
    status=models.CharField(max_length=255)
    description=models.CharField(max_length=255)
    
    def __str__(self):
        return self.code

class OfficeCode(models.Model):
    code=models.CharField(max_length=255)
    status=models.CharField(max_length=255)
    description=models.CharField(max_length=255)
    
    def __str__(self):
        return self.code
    
class JobCode(models.Model):
    code=models.CharField(max_length=255)
    status=models.CharField(max_length=255)
    description=models.CharField(max_length=255)
    
    def __str__(self):
        return self.code
class Timesheet(models.Model):
    """
    Represent record a log created by user to track projects.
    """
    client = models.CharField(max_length=200)
    job_code=models.CharField(max_length=255)
    time = models.DecimalField(max_digits=20, decimal_places=2)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    activity = models.ForeignKey(
        Activity, on_delete=models.CASCADE
    )
    CHOICES = (
        ('Billable Hours', 'Billable Hours'),
        ('Non Billable Hours', 'Non Billable Hours'),
       
    )
    hour_status = models.CharField(max_length=300, choices = CHOICES)
    date=models.DateField(auto_now_add=True)
    taskdate=models.DateField(max_length=255, blank=True)
    start_time = models.DateTimeField(auto_now_add=True,blank=True)
    description = models.TextField(null=True, blank=True)
    


    class Meta:
        verbose_name_plural = "Timesheet"

    def __str__(self):
        return str(self.user)

    def get_absolute_url(self):
        return reverse('core:entry-detail', kwargs={'pk': self.pk})

    def clean(self):
        """
        Raise Error when a Start time of a Entry > End time of a Entry
        """
        # if self.start_time >= self.end_time:
        #     raise ValidationError("Start time should be less than End Time")

    @property
    def total_duration(self):
        """
        Entry's property for the total duration alloted
        """
        # return self.end_time - self.start_time

    @property
    def time_left(self):
        """
        Entry's property for the total duration left
        """
        # time = self.end_time - timezone.now().replace(microsecond=0)
        # if time < timedelta(seconds=1):
        #     time = timedelta(seconds=0)
        # return time

    @property
    def format_time_left(self):
        """
        Format the time left into Day-Hr-Min-Sec
        """
        # time = self.end_time + timedelta(hours=5, minutes=30)
        # return time.strftime("%m/%d/%Y %H:%M:%S")

    @property
    def is_active(self):
        """
        Check the Expiry of the Entry
        """
        # return timezone.now() < self.end_time

    def time_left_sec(self):
        """
        Format the time left in seconds.
        """
        # td = self.time_left
        # seconds = td.seconds + td.days * 24 * 3600
        # return seconds


def pre_save_entry_handler(sender, instance, *args, **kwargs):
    """
    Raise Error when a Start time of a Entry > End time of a Entry
    """
    # if instance.start_time >= instance.end_time:
    #     raise ValidationError("Start time should be less than End Time")



class Event(models.Model):
    title = models.CharField(max_length=200)
    start_time = models.DateTimeField(auto_now_add=True)
    time = models.DecimalField(max_digits=20, decimal_places=2)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    activity = models.ForeignKey(
        Activity, on_delete=models.CASCADE
    )
    date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
   
    

