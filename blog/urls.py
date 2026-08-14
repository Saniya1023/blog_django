from django.urls import path
from . import views

urlpatterns = [
    path("" , views.home , name ="home"), 
    path("register/" , views.register , name = 'register'),
    path("login/" , views.login_view , name="login"),
    path("logout/", views.logout_view , name="logout"),
    path("dashboard/" , views.dashboard,name='dashboard'),
    path("articles/create/" , views.create_article , name="create_article"),
    path("articles/my/", views.my_articles, name="my_articles"),
    path("articles/<int:article_id>/edit/", views.edit_article, name="edit_article"),
    path("article/delete/<int:pk>/", views.delete_article, name='delete_article'),
]