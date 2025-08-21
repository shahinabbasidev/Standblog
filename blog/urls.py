from django.urls import path
from . import views
from .views import ArticleDetailView

app_name = "blog"
urlpatterns = [
    path("detail/<slug:slug>", views.article_detail, name="article_detail"),
    path("detail/<slug:slug>", ArticleDetailView.as_view(), name="article_detail"),
    path("list", views.article_list, name="article_list"),
    path("category/<int:pk>", views.category_detail, name="article_category" ),
    path("search", views.search, name="search_article"),
    path("contactus", views.contactus, name="contact_us"),
    path("like/<slug:slug>/<int:pk>", views.like_article, name="like_article"),
]