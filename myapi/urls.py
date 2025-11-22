from django.urls import path, include
from django.urls import path
from . import views

urlpatterns = [
    path("api/", include("api.urls")),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('profile/', views.get_user_profile, name='profile'),
]
