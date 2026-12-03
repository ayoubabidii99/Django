from django.urls import path

from .views import home, listSpecialities


urlpatterns = [
    path('home/<str:name>', home, name='home'),
    path('Specialities/', listSpecialities, name='listSpecialities'),


]