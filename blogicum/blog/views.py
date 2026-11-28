"""Функция-обработчики для приложения blog."""
from blog.models import Category, Post
from django.shortcuts import get_object_or_404, render  # type: ignore
from django.utils import timezone  # type: ignore

from blog.constants import MAIN_PAGE_POSTS_LIMIT


def get_queryset(queryset=None):
    """Формирование queryset опубликованных постов с фильтрами."""
    return (queryset or Post.objects).select_related(
        'category',
        'location',
        'author'
    ).filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    """Функция-обработчик на главную."""
    post_list = get_queryset().order_by('-pub_date')[:MAIN_PAGE_POSTS_LIMIT]
    context = {'post_list': post_list}
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """Функция-обработчик с конкретным постом."""
    post = get_object_or_404(get_queryset(), pk=post_id)
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """Функция-обработчик для категорий постов."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    post_list = get_queryset(category.posts.all()).order_by('-pub_date')
    context = {
        'category': category,
        'post_list': post_list,
    }
    return render(request, 'blog/category.html', context)
