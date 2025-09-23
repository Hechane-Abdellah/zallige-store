from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'accounts'  

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    # password reset paths if needed
    path('password_reset/', 
         auth_views.PasswordResetView.as_view(template_name='accounts/password_reset.html'), 
         name='password_reset'),
    # <li><a class="dropdown-item" href="{% url 'accounts:profile' %}">Profile</a></li>
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('change_password/', views.change_password, name='change_password'),
    # <li><a class="dropdown-item" href="{% url 'accounts:order_history' %}">My Orders</a></li>
    path('orders/', views.order_history, name='order_history'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
    # {% url 'accounts:cancel_order' order.id %}
    path('orders/<int:order_id>/cancel/', views.cancel_order, name='cancel_order'),
]