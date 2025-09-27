from django.urls import path
from users.views import Register, Profile, Delete

urlpatterns = [
    path('register/', Register.as_view(), name='register'),
    path('profile/', Profile.as_view(), name='profile'),
    path('delete/', Delete.as_view(), name='delete'),
]
