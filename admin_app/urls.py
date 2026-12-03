from django.urls import path

from . import views

urlpatterns = [
    # Login and signup APIs
    path('ping/', views.ping, name='ping'),
    path('admin/create/', views.create_admin, name='create_admin'),
    path('admin/login/', views.login_admin, name='login_admin'),
    path('admin/forgot-password/', views.forgot_password, name='forgot_password'),
    path('admin/verify-otp/', views.verify_otp, name='verify_otp'),
    path('admin/reset-password/', views.reset_password, name='reset_password'),

    # dashboard APIs
    path('admin/dashboard/overall/', views.getDashboardOverall, name='getDashboardOverall'),
    path('admin/dashboard/aum-trend/', views.getAumTrend, name='getAumTrend'),
]
