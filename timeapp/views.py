from django.shortcuts import render
from django.http import JsonResponse
from django.shortcuts import render
from django.core import serializers
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
from django.http import HttpResponseRedirect
from django.contrib.auth.models import Group, User
from django.views import View
from .models import * 
from django.http import HttpResponse
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView, FormView
from django.urls import reverse_lazy

from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.models import User,Group
from django.db.models.functions import Extract

# Imports for Reordering Feature
from django.views import View
from django.shortcuts import redirect
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate , login as loginUser , logout


from .models import *
from dateutil import *
from dateutil.parser import *
from .utils import Calendar

from datetime import datetime
from django.shortcuts import render
from django.http import HttpResponse
from django.views import generic
from django.utils.safestring import mark_safe

from .models import *
from .utils import Calendar
from django.contrib import messages
from DateTime import DateTime
from django.utils.translation import gettext as _
from django.http import HttpResponse
from django.db.models import Sum,Avg,Count, Value
from django.db.models import Q
from django.db.models import F, ExpressionWrapper, FloatField,IntegerField
from django.db.models.functions import ExtractDay, ExtractMonth, ExtractQuarter, ExtractWeek,ExtractIsoWeekDay, ExtractWeekDay, ExtractIsoYear, ExtractYear


@csrf_exempt
def login(request):
    global _username
    global _password
    if request.method == 'POST':
        _username = request.POST['_username']
        _password = request.POST['_password']
        user = authenticate(username = _username , password = _password)
        if user is not  None:
            loginUser(request , user)
            return redirect('home')
            
        else:
            messages.error(request,'Invalid Credentials')
            return redirect('login')


    return render(request,'sign-in.html')

@login_required(login_url='login')
@csrf_exempt
def client(request):
    if request.user.is_authenticated:
        if request.method =='POST':
            start = request.POST['_client']
            activity= Timesheet.objects.filter(client=start)
            if Timesheet.objects.filter(client=start).exists():
                return render(request,'client.html',context={'activity':activity})
            else:
                messages.error(request,'No Summary Available for client')
                return render(request,'error.html')
                
        
    
@login_required(login_url='login')
@csrf_exempt
def home(request):
    activity= Activity.objects.all()
    userS=User.objects.all().order_by('id')
    timesheet = Timesheet.objects.all()
    my_date = date.today()
    year, week_num, day_of_week = my_date.isocalendar()
    print("Week #" + str(week_num) + " of year " + str(year))
    print(my_date)
    user = request.user
    todos = Task.objects.filter(user = user).count
    summary= Activity.objects.filter(user=user)
    sss= Activity.objects.filter(user=user).count
    prof = User.objects.filter(username=user)
    totalusers = User.objects.count
    accept=Acceptance.objects.filter(user=user)
    cli=ClientCode.objects.all
    if request.method =='POST':
        start = request.POST['_stday']
        end=request.POST['_etday']
        tmanage= request.user
        taf=User.objects.filter(username=user)
        sum_count=Timesheet.objects.filter(user=tmanage,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
        total_income =Timesheet.objects.filter(user=tmanage,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
        test=Timesheet.objects.all()
        if Timesheet.objects.filter(user=tmanage).exists():
            sun=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Billable Hours',taskdate__range=(start, end))
            mon=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Billable Hours',taskdate__range=(start, end))
            mon2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            sun2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            tue2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            wed2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            thur2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            frid2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            sat2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            sun3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            mon3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            tue3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            wed3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            thur3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            frid3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            sat3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            tue=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Billable Hours',taskdate__range=(start, end))
            wed=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Billable Hours',taskdate__range=(start, end))
            thur=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Billable Hours',taskdate__range=(start, end))
            frid=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Billable Hours',taskdate__range=(start, end))
            sat=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Billable Hours',taskdate__range=(start, end))
            sun1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            mon1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            tue1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            wed1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            thur1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            frid1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            sat1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Non Billable Hours',taskdate__range=(start, end))
            aa=list(mon2)[0]
            for r in sun2:
                if r is None:
                    r='0'
                else:
                    r=r
                    
            for ar in sun3:
                if ar is None:
                    ar='0'
                else:
                    ar=ar
                
            for at in sat2:
                if at is None:
                    at='0'
                else:
                    at=at
                        
            for at2 in sat3:
                if at2 is None:
                    at2='0'
                else:
                    at2=at2
            
            for v in mon3:
                if v is None:
                    v ='0'
                else:
                    v=v
            
            for m in mon2:
                if m is None:
                    m='0'
                else:
                    m=m
            
            for y in tue3:
                if y is None:
                    y ='0'
                else:
                    y=y
                
            
            for x in tue2:
                if x is None:
                    x='0'
                else:
                    x=x
            
            for a in wed2:
                if a is None:
                    a='0'
                else:
                    
                    a=a
                    
            for b in wed3:
                if b is None:
                    b='0'
                else:
                    b=b
            
            for t in thur2:
                if t is None:
                    t='0'
                else:
                    t=t
                    
                    
            for h in thur3:
                if h is None:
                    h='0'
                else:
                    h=h
                    
            
            for f in frid2:
                if f is None:
                    f='0'
                else:
                    f=f
            
            for u in frid3:
                if u is None:
                    u='0'
                else:
                    u=u
                        
            
            for g in sum_count:
                if g is None:
                    g='0'
                else:
                    g=g
            
            for l in total_income:
                if l is None:
                    l='0'
                else:
                    l=l
            
            
            try:
                monsum=(int(m))/(int(v)+int(m))*100
        
            except ZeroDivisionError:
                monsum=0

            try:
                tuesum=(int(x))/(int(x)+int(y))*100
            except ZeroDivisionError:
                tuesum=0;
                
            try:
                wedsum=(int(a))/(int(a)+int(b))*100
            except ZeroDivisionError:
                wedsum=0;
                
                
            try:
                thusum=(int(t))/(int(t)+int(h))*100
            except ZeroDivisionError:
                thusum=0
            
            try:
                frisum=(int(f))/(int(f)+int(u))*100
            except ZeroDivisionError:
                frisum=0
                
            try:
                avisum=(int(g))/(int(g)+int(l))*100
            except ZeroDivisionError:
                avisum=0;
            try:
                avsat=(int(at))/(int(at)+int(at2))*100
            except ZeroDivisionError:
                avsat=0
            try:
                avsun=(int(r))/(int(r)+int(ar))*100
            except ZeroDivisionError:
                avsun=0
            tsum=str(round(monsum))
            tusm=str(round(tuesum))
            wesm=str(round(wedsum))
            thsm=str(round(thusum))
            fsm=str(round(frisum))
            avsm=str(round(avisum))
            avst=str(round(avsat))
            avsn=str(round(avsun))
            hm=str(round(int(v)+int(m)))
            ht=str(round(int(x)+int(y)))
            hw=str(round(int(a)+int(b)))
            hr=str(round(int(t)+int(h)))
            hf=str(round(int(f)+int(u)))
            hs=str(round(int(at)+int(at2)))
            hn=str(round(int(r)+int(ar)))
            ha=str(round(int(g)+int(l)))
            print(monsum)
            context2={'cli':cli,'hm':hm,'ht':ht,'hw':hw,'hr':hr,'hf':hf,'hs':hs,'hn':hn,'ha':ha,'sun2':sun2,'sun3':sun3,'sat2':sat2,'sat3':sat3,'avsn':avsn,'avst':avst,'sun1':sun1,'sun':sun,'sat1':sat1,'sat':sat,'taf':taf,'avsm':avsm,'fsm':fsm,'thsm':thsm,'wesm':wesm,'tusm':tusm,'tsum':tsum,'total_income':total_income,'tue3':tue3,'wed3':wed3,'thur3':thur3,'frid3':frid3,'mon3':mon3,'tue2':tue2,'wed2':wed2,'thur2':thur2,'frid2':frid2,'mon2':mon2,'sum_count':sum_count,'activity':activity,'timesheet':timesheet,'user':userS,'prof':prof,'mon':mon,'tue':tue,'wed':wed,'thur':thur,'frid':frid,'mon1':mon1,'tue1':tue1,'wed1':wed1,'thur1':thur1,'frid1':frid1}
            return render(request,'rtl.html',context2)
        else:
            messages.error(request,'No Timesheet available for your account')
            return render(request,'error.html')

    return render(request,'dashboard.html', context={'todos' : todos , 'totalusers' : totalusers , 'summary':summary , 'prof':prof , 'sss':sss ,'accept':accept,'cli':cli})

class TaskList(ListView):
    model = Task
    context_object_name = 'tasks'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = context['tasks'].filter(user=self.request.user)
        context['count'] = context['tasks'].filter(complete=False).count()

        return context

class SummaryList(ListView):
    model = Activity
    context_object_name = 'activity'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['summary'] = context['activity'].filter(user=self.request.user)
        context['count'] = context['activity'].filter(complete=False).count()
    
class CalendarView(generic.ListView):
    model = Event
    template_name = 'timeapp/timesheet.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # use today's date for the calendar
        d = get_date(self.request.GET.get('day', None))

        # Instantiate our calendar class with today's year and date
        cal = Calendar(d.year, d.month)

        # Call the formatmonth method, which returns our calendar as a table
        html_cal = cal.formatmonth(withyear=True)
        context['calendar'] = mark_safe(html_cal)
        return context

def get_date(req_day):
    if req_day:
        year, month = (int(x) for x in req_day.split('-'))
        return date(year, month, day=1)
    return datetime.today()

# Create your views here.
def get_date(req_day):
    if req_day:
        year, month = (int(x) for x in req_day.split('-'))
        return date(year, month, day=1)
    
    return datetime.today()

@csrf_exempt
@login_required(login_url='login')
def consolidate(request):
    # username=_username
    if request.user.is_authenticated:
        user = request.user
        prof = User.objects.filter(username=user)
        activity= Activity.objects.all()
        userS=User.objects.all().order_by('id')
        timesheet = Timesheet.objects.all()
        
        my_date = date.today()
        year, week_num, day_of_week = my_date.isocalendar()
        print("Week #" + str(week_num) + " of year " + str(year))
        print(my_date)
        if request.method =='POST':
            start = request.POST['_stday']
            end=request.POST['_etday']
            tdate=end
            tmanage= request.POST.get('take')
            taf=User.objects.filter(id=tmanage)
            sum_count=Timesheet.objects.filter(user=tmanage,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            total_income =Timesheet.objects.filter(user=tmanage,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
            test=Timesheet.objects.all()
            
            if Timesheet.objects.filter(user=tmanage).exists():
                sun=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Billable Hours',taskdate__range=(start, end))
                mon=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Billable Hours',taskdate__range=(start, end))
                mon2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                sun2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                tue2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                wed2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                thur2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                frid2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                sat2=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                sun3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                mon3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                tue3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                wed3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                thur3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                frid3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                sat3=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
                tue=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Billable Hours',taskdate__range=(start, end))
                wed=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Billable Hours',taskdate__range=(start, end))
                thur=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Billable Hours',taskdate__range=(start, end))
                frid=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Billable Hours',taskdate__range=(start, end))
                sat=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Billable Hours',taskdate__range=(start, end))
                sun1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=1,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                mon1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=2,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                tue1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=3,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                wed1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=4,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                thur1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=5,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                frid1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=6,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                sat1=Timesheet.objects.filter(user=tmanage,taskdate__week_day=7,hour_status ='Non Billable Hours',taskdate__range=(start, end))
                
                aa=list(mon2)[0]
                for r in sun2:
                    if r is None:
                        r='0'
                    else:
                        r=r
                
                for ar in sun3:
                    if ar is None:
                        ar='0'
                    else:
                        ar=ar
                
                for at in sat2:
                    if at is None:
                        at='0'
                    else:
                        at=at
                        
                for at2 in sat3:
                    if at2 is None:
                        at2='0'
                    else:
                        at2=at2
                
                for v in mon3:
                    if v is None:
                         v ='0'
                    else:
                        v=v
                        
                for m in mon2:
                    if m is None:
                        m='0'
                    else:
                        m=m
                
                for y in tue3:
                    if y is None:
                        y ='0'
                    else:
                        y=y
                             
                for x in tue2:
                    if x is None:
                        x='0'
                    else:
                        x=x
                        
                for a in wed2:
                    if a is None:
                        a='0'
                    else:
                        a=a
                for b in wed3:
                    if b is None:
                        b='0'
                    else:
                        b=b
                for t in thur2:
                    if t is None:
                        t='0'
                    else:
                        t=t
                for h in thur3:
                    if h is None:
                        h='0'
                    else:
                        h=h
                for f in frid2:
                    if f is None:
                        f='0'
                    else:
                        f=f
                for u in frid3:
                    if u is None:
                        u='0'
                    else:
                        u=u
                        
                for g in sum_count:
                    if g is None:
                        g='0'
                    else:
                        g=g
                
                for l in total_income:
                    if l is None:
                        l='0'
                    else:
                        l=l
                        
                        
               
                try:
                    monsum=(int(m))/(int(v)+int(m))*100
                except ZeroDivisionError:
                    monsum=0
                
                try:
                    tuesum=(int(x))/(int(x)+int(y))*100
                except ZeroDivisionError:
                    tuesum=0;
                
                try:
                    wedsum=(int(a))/(int(a)+int(b))*100
                except ZeroDivisionError:
                    wedsum=0;
                
                
                try:
                    thusum=(int(t))/(int(t)+int(h))*100
                except ZeroDivisionError:
                    thusum=0
                    
                try:
                    frisum=(int(f))/(int(f)+int(u))*100
                except ZeroDivisionError:
                    frisum=0
                
                try:
                    avisum=(int(g))/(int(g)+int(l))*100
                except ZeroDivisionError:
                    avisum=0;
                try:
                    avsat=(int(at))/(int(at)+int(at2))*100
                except ZeroDivisionError:
                    avsat=0
                    
                try:
                    avsun=(int(r))/(int(r)+int(ar))*100
                except ZeroDivisionError:
                    avsun=0
                
                tsum=str(round(monsum))
                tusm=str(round(tuesum))
                wesm=str(round(wedsum))
                thsm=str(round(thusum))
                fsm=str(round(frisum))
                avsm=str(round(avisum))
                avst=str(round(avsat))
                avsn=str(round(avsun))
                hm=str(round(int(v)+int(m)))
                ht=str(round(int(x)+int(y)))
                hw=str(round(int(a)+int(b)))
                hr=str(round(int(t)+int(h)))
                hf=str(round(int(f)+int(u)))
                hs=str(round(int(at)+int(at2)))
                hn=str(round(int(r)+int(ar)))
                ha=str(round(int(g)+int(l)))
                print(monsum)
                context2={'tdate':tdate,'hm':hm,'ht':ht,'hw':hw,'hr':hr,'hf':hf,'hs':hs,'hn':hn,'ha':ha,'sun2':sun2,'sun3':sun3,'sat2':sat2,'sat3':sat3,'avsn':avsn,'avst':avst,'sun1':sun1,'sun':sun,'sat1':sat1,'sat':sat,'taf':taf,'avsm':avsm,'fsm':fsm,'thsm':thsm,'wesm':wesm,'tusm':tusm,'tsum':tsum,'total_income':total_income,'tue3':tue3,'wed3':wed3,'thur3':thur3,'frid3':frid3,'mon3':mon3,'tue2':tue2,'wed2':wed2,'thur2':thur2,'frid2':frid2,'mon2':mon2,'sum_count':sum_count,'activity':activity,'timesheet':timesheet,'user':userS,'prof':prof,'mon':mon,'tue':tue,'wed':wed,'thur':thur,'frid':frid,'mon1':mon1,'tue1':tue1,'wed1':wed1,'thur1':thur1,'frid1':frid1}

                return render(request,'timesearch.html',context2)
            else:
                messages.error(request,'No Timesheet Available For Selected User')
                return render(request,'error.html')

        
        context={'activity':activity,'timesheet':timesheet,'user':userS,'prof':prof}
        
        if user.groups.filter(name='Management'):
            return render(request,'timesheet.html',context)
        else:
            messages.error(request,'Permission Denied ,Only supervisors can view Timesheets')
            return render(request,'error.html')

@csrf_exempt
@login_required(login_url='login')
def timesheet(request):
    user = request.user
    if request.method =='POST':
        start = request.POST['_stday']
        end=request.POST['_etday']
        out=User.objects.all()
        test=Timesheet.objects.filter(taskdate__range=(start, end)).values('user','user__last_name','user__first_name','user__employee__department','user__employee__charge_out_rate','user__employee__level').annotate(sum1=Sum('time',filter=Q(hour_status ='Billable Hours')),sum2=Sum('time',filter=Q(hour_status ='Non Billable Hours')),sum3=Sum('time'),sum5=F('user__employee__charge_out_rate'))
        audit=Timesheet.objects.filter(taskdate__range=(start, end)).values('user__employee__department').annotate(sum1=Sum('time',filter=Q(hour_status ='Billable Hours')),sum2=Sum('time',filter=Q(hour_status ='Non Billable Hours')),sum3=Sum('time'),sum4=Count('user',distinct=True),sum5=Avg('user__employee__charge_out_rate'))
        # t2=Timesheet.objects.filter(taskdate__range=(start, end)).annotate(sum1=Sum('time',filter=Q(hour_status ='Billable Hours')),sum2=Sum('time',filter=Q(hour_status ='Non Billable Hours')),sum3=Sum('time'),sum4=Count('user',distinct=True),sum5=Avg('user__employee__charge_out_rate'))
        audit2=User.objects.filter(employee__department='Audit').count
        audit3=User.objects.filter(employee__department='Advisory').count
        audit4=User.objects.filter(employee__department='Forensic').count
        audit5=User.objects.filter(employee__department='Digital').count
        audit6=User.objects.filter(employee__department='Human Resources').count
        t1=Timesheet.objects.filter(taskdate__range=(start, end)).values('user').distinct().count
        t7=Timesheet.objects.filter(taskdate__range=(start, end)).aggregate(Avg('user__employee__charge_out_rate')).values()
        t2=Timesheet.objects.filter(taskdate__range=(start, end)).aggregate(Sum('time')).values()
        t3=Timesheet.objects.filter(hour_status ='Non Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
        t4=Timesheet.objects.filter(hour_status ='Billable Hours',taskdate__range=(start, end)).aggregate(Sum('time')).values()
        test5=Timesheet.objects.filter(taskdate__range=(start, end)).values('user','user__last_name','user__first_name','user__employee__department','user__employee__charge_out_rate','user__employee__level').annotate(sum1=Sum('time',filter=Q(hour_status ='Billable Hours')),sum2=Sum('time',filter=Q(hour_status ='Non Billable Hours')),sum3=Sum('time'),sum5=F('user__employee__charge_out_rate'))

        u=[]
        t=[]
        n=[]
        v=[]
        cc=[]
        for ee in test5:
            ae = ee['sum5']
            if ae is None:
                ae='0'
            else:
                ae=ae
            be = ee['sum1']
            
            if be is None:
                be='0'
            else:
                be=be
            try:
                lb =int(ae)*int(be)
            except e as Exception:
                lb=0
            cc.append(lb)
            
        print(cc)
        
        for bb  in t4:
            if bb is None:
                bb='0'
            else:
                bb=bb
                
        aa=int(bb)
        
        for zz in t2:
            if zz is None:
                zz='0'
            else:
                zz=zz
        
        tt=int(zz) 
        
        for yy in t3:
            if yy is None:
                yy='0'
            else:
                yy=yy
        dd=int(yy)
        
        for rr in t7:
            if rr is None:
                rr='0'
            else:
                rr=rr
        print(rr)
        mm=int(rr)
        
        for k  in audit:
            x = k['sum3']
            if x is None:
                x='0'
            else:
                x=x
            
            y=k['sum5']
            
            if y is None:
                y='0'
            else:
                y=y
            bl=int(x)*int(y)
            u.append(bl)
            
            h=k['sum1']
            if h is None:
                h='0'
            else:
                h=h
                
            c=k['sum2']
            if c is None:
                c='0'
            else:
                c=c
                
            try:
                lb =(int(h)/(int(h) + int(c)))*100
            except ZeroDivisionError:
                lb=0
            
            
            print(u)
            t.append(lb)
            print(x)
        print(t)
        op=sum(u)
        po=round(sum(t)/len(t))
        print(op)
        print(po)
        for q in test:
            r=q['sum1']
            if r is None:
                r='0'
            else:
                r=r
            
            j=q['sum2']
            
            if j is None:
                j='0'
            else:
                j=j
                
            try:
                um=(int(r)/(int(r)+int(j)))*100
            except ZeroDivisionError:
                um=0
            n.append(um)
            
            g=q['sum3']
            if g is None:
                g='0'
            else:
                g=g
            
            f=k['sum5']
       
            if f is None:
                f='0'
            else:
                f=f
             
            lp = int(g)*int(f)
            v.append(lp)
        
        op =round(sum(cc))
        bo=round(sum(n)/len(n)) 
        to=sum(v)
        context={'to':to,'bo':bo,'po':po,'op':op,'dd':dd,'tt':tt,'aa':aa,'test':test,'audit2':audit2,'audit3':audit3,'audit4':audit4,'audit5':audit5,'audit':audit,'t1':t1,'t2':t2,'t4':t4}
        
        if user.groups.filter(name='Management'):
            return render(request,'time.html',context)
        
        else:
            messages.error(request,'Permission Denied ,Only supervisors can view Timesheets')
            return render(request,'error.html')
    
    return render(request,'time.html')
def prev_month(d):
    first = d.replace(day=1)
    prev_month = first - timedelta(days=1)
    month = 'month=' + str(prev_month.year) + '-' + str(prev_month.month)
    return month



def next_month(d):
    days_in_month = calendar.monthrange(d.year, d.month)[1]
    last = d.replace(day=days_in_month)
    next_month = last + timedelta(days=1)
    month = 'month=' + str(next_month.year) + '-' + str(next_month.month)
    return month

@csrf_exempt
@login_required(login_url='login')
def projects(request):

    if request.user.is_authenticated:
        cli=ClientCode.objects.all
        jli=JobCode.objects.all
        oli=OfficeCode.objects.all
        user = request.user
        if request.method =='POST':
            user = request.user
            _charge = request.POST['_charge']
            # _code = request.POST['_code']
            _status ='Completed'
            _client = request.POST['_client']
            _hrstatus = request.POST['_hrstatus']
            _descrip=request.POST['_descrip']
            _time=request.POST['_totalhours']
            job=request.POST['_job']
            tday=request.POST['_tday']
            timetotal =0;
            created_obj =Activity.objects.create(user=user,charge=_charge,code=job,job_code=job,activity_status=_status,client=_client,description=_descrip)
            created_obj2 =Timesheet.objects.create(user=user,activity=created_obj,client=_client,job_code=job,hour_status=_hrstatus,time=_time,taskdate=tday,description=_descrip)
            created_obj3=Event.objects.create(user=user,activity=created_obj,title=job,time=_time)
        
        results = Activity.objects.filter(user=user)
        results2= Task.objects.filter(user=user)
        final_res = {'results':results,'results2':results2,'cli':cli,'jli':jli,'oli':oli}


    return render(request,'billing.html',final_res)

def attendance(request):
    return render(request,'dashboard.html')

@csrf_exempt
@login_required(login_url='login')
def timestatus(request):
    if request.user.is_authenticated:
        if request.method =='POST':
            user = request.POST['_user']
            taf=User.objects.get(username=user)
            comment = request.POST['_comment']
            acceptance_status = request.POST['_acceptance_status']
            created_obj = Acceptance.objects.create(user=taf,comment=comment,acceptance_status=acceptance_status)
            return redirect('consolidate')
        
    
@login_required(login_url='login')
def profile(request):
    aa = _username
    prof = User.objects.filter(username=aa)
    return render(request,'profile.html',{'prof':prof})

@login_required(login_url='login')
def delete_todo(request , id ):
    print(id)
    Activity.objects.get(pk = id).delete()
    return redirect('projects')

def signout(request):
    logout(request)
    return redirect('login')

    

