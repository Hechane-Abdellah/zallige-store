from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/update/<int:item_id>/', views.update_cart, name='update_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('update-item/<int:item_id>/', views.update_order_item_quantity, name='update_item'),
    path('remove-item/<int:item_id>/', views.remove_order_item, name='remove_item'),
    path('cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),
]