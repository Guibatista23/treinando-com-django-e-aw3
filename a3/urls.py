# urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.produto_list, name='produto_list'),
    path('update/<int:pk>/', views.produto_update, name='produto_update'),
    path('delete/<int:pk>/', views.produto_delete, name='produto_delete'),
]