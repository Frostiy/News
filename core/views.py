from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, DetailView
from django.views import View
from unicodedata import category
from datetime import datetime
from core.models import Article, Newsletter, Comment, Category


def home_view(request):
    main_articles = Article.objects.order_by('-important', '-views')[:9]
    today = datetime.today()
    context = {
        'main_articles': main_articles,
        'today': today,
    }
    return render(request, 'index.html', context)


class NewsletterCreateView(View):
    def post(self, request):
        Newsletter.objects.create(
            email = request.POST['email'],
        )
        return redirect('home')


class ArticleDetailView(View):
    def get(self, request, slug):
        article = get_object_or_404(Article, slug=slug)
        like_articles = Article.objects.exclude(slug=slug).filter(category=article.category).order_by('-created_at')[:4]
        context = {
            'article': article,
            'like_articles': like_articles,
        }
        return render(request, 'article-details.html', context)

    def post(self, request, slug):
        article = get_object_or_404(Article, slug=slug)
        Comment.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            text=request.POST.get('text'),
            article=article,
        )
        return redirect('article-details', slug=slug)


class CategoryDetailsView(View):
    def get(self, request, pk):
        category = get_object_or_404(Category, pk=pk)
        articles = category.article_set.all()

        context = {
            'category': category,
            'articles': articles,
        }
        return render(request, 'category-details.html', context)

from django.shortcuts import render

def error_404_view(request, exception):
    return render(request, '404.html', status=404)