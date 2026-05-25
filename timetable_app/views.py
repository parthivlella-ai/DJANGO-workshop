from django.shortcuts import render

def upload_timetable(request):
    return render(request, 'timetable.html')