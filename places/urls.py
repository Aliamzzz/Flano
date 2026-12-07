from django.urls import path
from . import views

app_name = "places"
urlpatterns = [
    path("", views.discover, name="discover"),
    path("<slug:slug>/", views.detail, name="detail"),
    path("<slug:slug>/review/", views.add_review, name="review"),
]
