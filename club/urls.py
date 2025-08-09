from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'), 
    path('login/', views.login_view, name='login'), 
    path('logout/', views.logout_view, name='logout'),  
    path('register/', views.register, name='register'), 
    path('<int:club_id>/join/', views.join_club, name='join_club'), 
    path('profile/<int:user_id>/', views.profile, name='profile'), 
    path('create_meeting/', views.create_meeting, name='create_meeting'),
    path('create_activity/<int:meeting_id>/', views.create_activity, name='create_activity'),
]
