from django.urls import path
from . import views

urlpatterns = [
    path('', views.posts, name='posts'),
    path('search/', views.search_user, name='search_user'),
    path('create/', views.create_post, name='create_post'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),

    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
]
