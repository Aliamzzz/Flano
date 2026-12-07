from django.urls import path
from . import views

app_name = "playlists"
urlpatterns = [
    path("new/", views.create, name="create"),
    path("<uuid:public_id>/", views.detail, name="detail"),
    path("<uuid:public_id>/edit/", views.edit, name="edit"),
    path("<uuid:public_id>/delete/", views.delete, name="delete"),
    path("<uuid:public_id>/add/", views.add_place, name="add_place"),
    path("<uuid:public_id>/remove/<int:place_id>/", views.remove_place, name="remove_place"),
]
