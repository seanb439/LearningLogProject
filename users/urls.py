#Django will handle the views internally, it has a built-in user authentication system

from django.urls import path, include
from . import views

app_name = 'users'

urlpatterns = [
    path('',include('django.contrib.auth.urls')), #parent page for urls
    path('register/', views.register, name='register')
]