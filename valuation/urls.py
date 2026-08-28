from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "evaluation/",
        views.evaluation,
        name="evaluation"
    ),

    path(
        "help/",
        views.help_page,
        name="help"
    ),

    path(
        "results/",
        views.results,
        name="results"
    ),

]
