from django.urls import path
from .  import views

urlpatterns = [
    path('', views.login, name='login'),
    path('home', views.home, name='home'),
    path('client', views.client, name='client'),
    path('profile', views.profile, name='profile'),
    path('attendance', views.attendance, name='attendance'),
    path('timesheet', views.timesheet, name='timesheet'),
    path('projects', views.projects, name='projects'),
    path('delete-todo/<int:id>',views.delete_todo, name='delete_todo' ),
    path('logout/',views.signout , name='signout' ),
    path('timestatus',views.timestatus, name='timestatus'),
    path('consolidate',views.consolidate, name='consolidate'),
    path('calendar', views.CalendarView.as_view(), name='calendar'),
]