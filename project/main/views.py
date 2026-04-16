from django.forms.models import construct_instance
from django.shortcuts import render
from django.http import HttpResponse
from .models import Category,News

def home(requests):
    categories = Category.objects.all()
    news = News.objects.all()
    context = {
        'categories': categories,
        'news': news,
        'title': " Sara yangiliklar "
    }
    return render(requests, "main/index.html", context)

def newss_detail(requests, newss_id):
    news_s = News.objects.get(id=newss_id)
    context = {
        'news' : news_s
    }
    return render(requests, 'main/detail.html', context)

def news_by_category(request, category_id):
    categories = Category.objects.all()
    category = Category.objects.get(pk=category_id)
    news = News.objects.filter(category_id=category_id)

    context = {
        'categories': categories,
        'news': news,
        'title': category.name
    }
    return render(request, 'main/index.html', context)


