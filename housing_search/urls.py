from django.urls import path
from . import views

app_name = 'housing_search'

urlpatterns = [
    path('', views.search_housing, name='search_housing'),
    path('api/search/', views.api_search, name='api_search'),
]
