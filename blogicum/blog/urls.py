from django.urls import path

from .views import (
    index,
    post_detail,
    category_posts,
    profile,
    create_post,
    edit_post,
    delete_post,
    add_comment,
    edit_comment,
    delete_comment,
    edit_profile,
)

app_name = 'blog'

urlpatterns = [
    path('', index, name='index'),
    path('posts/create/', create_post, name='create_post'),
    path('posts/<int:post_id>/', post_detail, name='post_detail'),
    path('posts/<int:post_id>/edit/', edit_post, name='edit_post'),
    path('posts/<int:post_id>/delete/', delete_post, name='delete_post'),
    path('posts/<int:post_id>/comment/', add_comment, name='add_comment'),
    path(
        'posts/<int:post_id>/edit_comment/<int:comment_id>/',
        edit_comment, name='edit_comment'
    ),
    path(
        'posts/<int:post_id>/delete_comment/<int:comment_id>/',
        delete_comment, name='delete_comment'
    ),
    path(
        'category/<slug:category_slug>/',
        category_posts, name='category_posts'
    ),
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('profile/<str:username>/', profile, name='profile'),
]
