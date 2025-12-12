from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name="loginn"),
    path('home/', views.home, name='home'),
    path('btn/', views.btn1, name='btn'),
    path('dropid/', views.dropid, name='dropid'),
    path('typog/', views.typog, name='typog'),
    
    path('register/', views.register, name='register'),
    path("verify-otp/", views.verify_otp, name="verify_otp"),
    path("profile/", views.profile, name="profile"),
    path("logout/", views.logout_view, name="logout"),
    path("password-reset/", views.password_reset_view, name="password_reset"),
    path('mdi/', views.mdi, name='mdi'),
    path('chartjs/', views.chartjs, name='chartjs'),
    path('basict/', views.basict, name='basict'),
    path('basicel/', views.basicel, name='basicel'),

    
    

] 