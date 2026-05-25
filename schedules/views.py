from django.shortcuts import render
from .models import Schedule


def home(request):
    schedules = Schedule.objects.all().order_by('departure_time')
    return render(request, 'schedules/home.html', {'schedules': schedules})