from django.http import Http404, HttpResponse
from django.shortcuts import render
from .models import Specialty


# Create your views here.
def home(request, name):
    return HttpResponse(f"Welcome {name} !!!")

def listSpecialities(request):
    liste=Specialty.objects.all()
    return render(request, 'liste.html', {'Specialities': liste})

def detailSpeciality(request, id):
    try:
        speciality=Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        return Http404("this doctor doesn't exist")
    liste_doctors=speciality.doctors.all()
    return render(request, 'detail_speciality.html', {'Spec': speciality, 'Doctors': liste_doctors})

