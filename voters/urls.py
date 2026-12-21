from django.urls import path
from . import views

app_name = "voters"
urlpatterns = [
    path("",views.index,name='index'),                              
    path("detail/<int:question_id>/",views.detail,name='detail'),
    path("results/<int:question_id>/",views.results,name='results'),
    path("vote/<int:question_id>/",views.vote,name='vote'),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("questions/", views.question_list, name="question_list"),
]