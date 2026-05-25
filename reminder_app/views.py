from django.shortcuts import render

def reminders(request):
    return render(request, 'reminder.html')