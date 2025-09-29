from django.urls import path
from .views import *
from . import views

urlpatterns = [
    # ---------- API endpoints ----------
    path("api/create/", destinationcreate.as_view(), name="api-destination-create"),
    path("api/detail/<int:id>/", destinationdetail.as_view(), name="api-destination-detail"),
    path("api/update/<int:id>/", destinationupdate.as_view(), name="api-destination-update"),
    path("api/delete/<int:id>/", destinationdelete.as_view(), name="api-destination-delete"),
    path("api/search/<str:name>/", destinationsearch.as_view(), name="api-destination-search"),

    # ---------- Template (frontend) ----------
    path("create_destination/", views.create_destination_view, name="create_destination"),
    path("destination_fetch/<int:id>/", views.fetch_destinations, name="destination_fetch"),
    path("destination_update/<int:id>/", views.update_destination_view, name="destination_update"),
    path("destination_delete/<int:id>/", views.delete_destination_view, name="destination_delete"),
    path("detail/<int:id>/", views.detail_destination_view, name="destination_detail"),
    path("", views.index, name="index"),
]
