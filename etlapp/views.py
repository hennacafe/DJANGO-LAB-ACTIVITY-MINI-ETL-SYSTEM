from django.shortcuts import render, redirect
from .etl import run_etl


def upload_and_run(request):
    if request.method == "POST":
        file = request.FILES['csvfile']
        with open("students.csv", "wb+") as f:
            for chunk in file.chunks():
                f.write(chunk)
        run_etl()
        return render(request, "success.html") 
    return render(request, "upload.html")