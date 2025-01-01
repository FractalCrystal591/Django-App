
from django.urls import path

from .views import (
    hello_world_view,
    GroupView,)

app_name = "myapiapp"

urlpatterns = [
    path("hello/", hello_world_view, name="hello"),
    path("groups/", GroupView.as_view(), name="groups"),
]
