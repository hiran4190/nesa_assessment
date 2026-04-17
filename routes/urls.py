from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('airports/', views.node_list, name='node_list'),
    path('airports/add/', views.node_create, name='node_create'),
    path('airports/<int:pk>/edit/', views.node_edit, name='node_edit'),
    path('airports/<int:pk>/delete/', views.node_delete, name='node_delete'),
    path('search/nth/', views.nth_node_search, name='nth_node'),
    path('search/longest/', views.longest_node, name='longest_node'),
    path('search/between/', views.between_airports, name='between_airports'),
]
