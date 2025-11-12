from django.conf import settings
from django.urls import path
from . import views
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),

    path('categories/', views.category_list, name='category_list'),
    path('category/add/', views.category_create, name='category_create'),
    path('category/delete/<int:pk>/', views.category_delete, name='category_delete'),

    path('product/add/', views.product_create, name='product_create'),
    path('product/edit/<int:pk>/', views.product_update, name='product_update'),
    path('product/delete/<int:pk>/', views.product_delete, name='product_delete'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
