"""
Do requests and chooses a template
Przygotowuje dane które są w szablonie
"""

from django.shortcuts import render, redirect
from .models import Activity

def home(request):
    if request.method == "POST":
        activity = request.POST.get("activity")
        duration = request.POST.get("duration")

        # creates a new record in database. we use data from the form and save them in Activity fields 
        Activity.objects.create(
            name=activity,
            duration=duration
        )

        return redirect("home") # after saving the activity django redirects us to home page (defined in timers/urls.py)

    activities = Activity.objects.all()


    context = {
        "activities": activities
    }

    return render(request, "timers/home.html", context)
