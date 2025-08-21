from django.shortcuts import render
from blog.models import Article, Post


def home(request):
    articles = Article.objects.all()
    recent_articles = Article.objects.all()
    posts = Post.objects.all()
    return render(request,"home/index.html",{'articles':articles,'posts':posts,"recent_articles":recent_articles})


def sidebar(request):
    data = {}
    return render(request,"includes/sidebar.html",data)


