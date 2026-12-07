from django.urls import path
from . import views

app_name = "businesses"
urlpatterns = [
    path("request/", views.submit_request, name="request"),
    path("<slug:slug>/", views.public_profile, name="profile"),
]
