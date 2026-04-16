from django.urls import path
from .views import home, newss_detail, news_by_category

urlpatterns = [
    path('', home, name='home'),
    path('cars/<int:newss_id>/', newss_detail, name='detail'),
    path('categories/<int:category_id>/', news_by_category, name='news_by_category'),
]