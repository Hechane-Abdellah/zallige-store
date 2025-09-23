
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  
    # urls des Products
    path('products/', views.product_list, name='product_list'),
    # urls de about Us
    path('about/', views.about_us, name='about_us'),
    # urls de contact
    path('contact/', views.contact, name='contact'),
    # {% url 'product_list_by_category' category.slug %}
    path('category/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('filter/', views.filter_products, name='filter_products'),
]
