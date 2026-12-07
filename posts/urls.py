from django.urls import path
from . import views

app_name = "posts"
urlpatterns = [
    path("new/place/<slug:slug>/", views.create_for_place, name="create_place"),
    path("new/business/<slug:slug>/", views.create_for_business, name="create_business"),
    path("<int:pk>/", views.detail, name="detail"),
    path("<int:pk>/like/", views.toggle_like, name="like"),
    path("<int:pk>/delete/", views.delete, name="delete"),
]
