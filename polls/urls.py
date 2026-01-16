from django.urls import path
from . import views

app_name = "polls"

urlpatterns = [
    path("", views.index, name="index"),
    # http://127.0.0.1:8000/polls/
    # (도메인주소, views로부터  함수 또는 클래스 호출, html에서 호출될 이름)
    path("<int:question_id>/", views.detail, name="detail"),
    path("<int:question_id>/results/", views.results, name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
]