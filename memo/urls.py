from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path('post/new/', views.create, name='create'),
    path('post/<int:pk>/edit/', views.update, name='update'),
]