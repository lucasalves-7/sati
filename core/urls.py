from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("lead/", views.create_lead, name="create_lead"),
]
