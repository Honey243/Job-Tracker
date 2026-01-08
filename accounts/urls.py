from django.urls import path
from .views import (
    login_view,
    register_view,
    logout_view,
    profile_view,
    edit_profile,
    CustomPasswordChangeView,
)

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', edit_profile, name='edit_profile'),
    path(
        'change-password/',
        CustomPasswordChangeView.as_view(),
        name='change_password'
    ),
]
