from django.urls import path, include
from .views import *

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('add/', add_job, name='add_job'),
    path('edit/<int:pk>/', edit_job, name='edit_job'),
    path('delete/<int:pk>/', delete_job, name='delete_job'),
    path('api/', include('jobs.api_urls')),

]
    