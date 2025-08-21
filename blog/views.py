from django.core.paginator import Paginator
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import DetailView

from blog.models import Article, Category, Comment, Message, Like
from .forms import ContactUsForm, MessageForm


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)

    if request.method == 'POST':
        parent_id = request.POST.get('parent_id')
        body = request.POST.get('body')
        Comment.objects.create(body=body, user=request.user, article=article, parent_id=parent_id)
    # recent_articles = Article.objects.all()[:3]
    return render(request, "blog/article_details.html", {"article": article})


def article_list(request):
    articles = Article.objects.all()
    page_number = request.GET.get('page')
    paginator_obj = Paginator(articles, 1)
    object_list = paginator_obj.get_page(page_number)
    return render(request, "blog/article_list.html", {"articles": object_list})


def category_detail(request, pk=None):
    category = get_object_or_404(Category, id=pk)
    articles = category.article_set.all()
    return render(request, "blog/article_list.html", {"articles": articles})


def search(request):
    q = request.GET.get('q')
    articles = Article.objects.filter(title__icontains=q)
    page_number = request.GET.get('page')
    paginator_obj = Paginator(articles, 1)
    object_list = paginator_obj.get_page(page_number)
    return render(request, 'blog/article_list.html', {"articles": object_list})


def contactus(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data['title']
            text = form.cleaned_data['text']
            email = form.cleaned_data['email']
            Message.objects.create(title=title, text=text, email=email)
    else:
        form = MessageForm()
    return render(request, 'blog/contact_us.html', {'form': form})


class ArticleDetailView(DetailView):
    model = Article

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.likes.filter(article__slug=self.object.slug, user_id=self.request.user.id).exists():
            context['is_liked'] = True
        else:
            context['is_liked'] = False
        return context


def like_article(request, slug, pk):
    if request.user.is_authenticated:
        try:
            like = Like.objects.get(article__slug=slug, user_id=request.user.id)
            like.delete()
        except:
            Like.objects.create(article_id=pk, user_id=request.user.id)

    return redirect('blog:article_detail', slug)
