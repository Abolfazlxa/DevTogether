from django.urls import path

from . import views
from .view import skill , project , profile

urlpatterns = [
    path('register/', views.RegisterView.as_view(),name='register'),
    path('login/', views.LoginView.as_view(),name='login'),
    path('panel/', views.PanelView.as_view(),name='panel'),
    path('logout/', views.LogoutView.as_view(),name='logout'),
    path('developer/', views.DeveloperView.as_view(),name='developer'),
    path('skill/add', skill.addskill,name='addskill'),
    path('skill/delete', skill.delete_skill,name='delete_skill'),
    path('project/add', project.add_project,name='add_project'),
    path('project/delete', project.delete_project,name='delete_project'),
    path('profile/edit', profile.updateprofile,name='profile_edit'),
    
]










