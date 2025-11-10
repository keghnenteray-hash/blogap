from django.urls import path
from . import views
from .views import PostListView, PostDetailView, CategoryPostListView

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path('logout/', views.logout_view, name='logout'),
    path('', PostListView.as_view(), name='post_list'),
    path('post/new/', views.post_create, name='post_create'),
    path('post/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),
    path('post/<slug:slug>/edit/', views.post_update, name='post_update'),
    path('post/<slug:slug>/delete/', views.post_delete, name='post_delete'),
    path('post/<slug:slug>/comment/', views.add_comment, name='add_comment'),
    path('comment/<int:pk>/delete/', views.delete_comment, name='delete_comment'),
    path('search/', views.search_posts, name='search'),
    path('search_page/', views.search, name='search_page'),
    path('category/<slug:slug>/', CategoryPostListView.as_view(), name='category_posts'),
]
