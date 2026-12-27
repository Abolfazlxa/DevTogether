from django.urls import path
from . import views

urlpatterns = [
    path('developer/<slug:slug>/', views.PortfolioView.as_view(), name='portfolio'),
    path('project/<int:pk>/', views.ProjectView.as_view(), name='project'),


]