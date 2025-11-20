from django.urls import path, include
from .views import someview

urlpatterns = [
    path('Publisher', someview),
]

