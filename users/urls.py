from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    # Authentication URLs
    path('register/', views.register, name='register'),
    
    # Profile Management
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.ProfileUpdateView.as_view(), name='profile-edit'),
    
    # User Preferences
    path('settings/theme/', views.change_theme, name='change-theme'),
    path('settings/notifications/', views.update_notifications, name='update-notifications'),
]