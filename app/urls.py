from django.urls import path
from .views import (HomePageView, AboutPageView, DisasterListView, DisasterDetailView,
                    DisasterCreateView, DisasterUpdateView, DisasterDeleteView)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('disaster/', DisasterListView.as_view(), name='disaster_list'),
    path('disaster/<int:pk>/', DisasterDetailView.as_view(), name='disaster_detail'),
    path('disaster/create/', DisasterCreateView.as_view(), name='disaster_create'),
    path('disaster/<int:pk>/delete/', DisasterDeleteView.as_view(), name='disaster_delete'),
    path('disaster/<int:pk>/edit/', DisasterUpdateView.as_view(), name='disaster_update'),
]
