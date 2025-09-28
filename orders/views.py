from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from products.models import Product
from django.utils import timezone
from django.urls import reverse


@login_required(login_url='/accounts/login/')
def add_to_cart(request, product_id):
    if request.method != 'POST':
        messages.error(request, "Invalid request method.")
        return redirect(reverse('product_list'))
    
    try:
        product = get_object_or_404(Product, id=product_id)
        
        # Récupérer la quantité depuis le formulaire
        quantity = int(request.POST.get('quantity', 1))
        unit = request.POST.get('unit', 'sq_ft')
        
        if quantity <= 0:
            messages.error(request, "Quantity must be greater than zero.")
            return redirect('product_detail', slug=product.slug)
        
        # Calculer le prix en fonction de l'unité
        if unit == 'tiles' and product.price_per_tile:
            price = product.price_per_tile
            final_quantity = quantity
            unit_display = f"{quantity} tile{'s' if quantity > 1 else ''}"
        elif unit == 'boxes':
            price = product.price_per_ft * product.ft_per_box
            final_quantity = quantity
            unit_display = f"{quantity} box{'es' if quantity > 1 else ''}"
        else:
            price = product.price_per_ft
            final_quantity = quantity
            unit_display = f"{quantity} sq FT²"
        
        order, created = Order.objects.get_or_create(
            user=request.user, 
            status='pending',
            defaults={
                'order_number': f'CART-{request.user.id}-{timezone.now().timestamp()}',
                'total_price': 0.00
            }
        )
        
        # Vérifier si le produit est déjà dans le panier
        order_item, created = OrderItem.objects.get_or_create(
            order=order,
            product=product,
            defaults={'price': price, 'quantity': final_quantity}
        )
        
        if not created:
            order_item.quantity += final_quantity
            order_item.price = price
            order_item.save()
        
        # Recalculer le prix total
        order.total_price = sum(item.price * item.quantity for item in order.items.all())
        order.save()
        
        messages.success(request, f"{unit_display} of {product.name} added to your cart.")
        
    except (ValueError, TypeError):
        messages.error(request, "Invalid quantity specified.")
    except Exception as e:
        messages.error(request, "An error occurred while adding the product to your cart.")
    
    # Rediriger vers la page précédente ou la page du produit
    referer = request.META.get('HTTP_REFERER')
    if referer:
        return redirect(referer)
    else:
        return redirect('product_detail', slug=product.slug)
    
    # Vérifier si le produit est déjà dans le panier
    order_item, created = OrderItem.objects.get_or_create(
        order=order,
        product=product,
        defaults={'price': price, 'quantity': final_quantity}
    )
    
    if not created:
        # Si le produit est déjà dans le panier, augmenter la quantité
        order_item.quantity += final_quantity
        order_item.price = price  # Mettre à jour le prix au cas où l'unité a changé
        order_item.save()
    
    # Recalculer le prix total de la commande
    order.total_price = sum(item.price * item.quantity for item in order.items.all())
    order.save()
    
    messages.success(request, f"{quantity} {unit} of {product.name} have been added to your cart.")
    
    # Redirection
    try:
        referer = request.META.get('HTTP_REFERER', '')
        if referer:
            return redirect(referer)
        else:
            return redirect(reverse('product_list'))
    except:
        return redirect(reverse('product_list'))
        
# Afficher les détails du panier
@login_required
def cart_detail(request):
    order = Order.objects.filter(user=request.user, status='pending').first()
    return render(request, 'accounts/order_detail.html', {'order': order})
# Mettre à jour la quantité d'un article dans le panier
@login_required
def update_cart(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__status='pending')
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            order_item.quantity = quantity
            order_item.save()
            messages.success(request, f"La quantité de {order_item.product.name} a été mise à jour.")
        else:
            order_item.delete()
            messages.success(request, f"{order_item.product.name} a été supprimé de votre panier.")
        
        # Recalculer le prix total de la commande
        order = order_item.order
        order.total_price = sum(item.price * item.quantity for item in order.items.all())
        order.save()
    
    return redirect('orders:cart_detail')
# Supprimer un article du panier
@login_required
def remove_from_cart(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__status='pending')
    product_name = order_item.product.name
    order_item.delete()
    
    # Recalculer le prix total de la commande
    order = order_item.order
    order.total_price = sum(item.price * item.quantity for item in order.items.all())
    order.save()
    
    messages.success(request, f"{product_name} a été supprimé de votre panier.")
    return redirect('orders:cart_detail')
# Processus de paiement (checkout)
@login_required
def checkout(request):
    order = Order.objects.filter(user=request.user, status='pending').first()
    
    if not order or order.items.count() == 0:
        messages.error(request, "Votre panier est vide.")
        return redirect('product_list')
    
    if request.method == 'POST':
        # Ici, vous pouvez ajouter la logique de traitement du paiement
        order.status = 'processing'
        order.save()
        messages.success(request, "Votre commande a été passée avec succès.")
        return redirect('product_list')
    
    return render(request, 'orders/checkout.html', {'order': order})

from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from products.models import Product
from django.utils import timezone
from django.urls import reverse
from django.views.decorators.http import require_POST



@login_required
@require_POST
def update_order_item_quantity(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user)
    
    try:
        new_quantity = int(request.POST.get('quantity', 1))
        
        if new_quantity <= 0:
            order_item.delete()
            messages.success(request, "Item removed from your order.")
        else:
            order_item.quantity = new_quantity
            order_item.save()
            messages.success(request, f"Quantity updated to {new_quantity}.")
        
        # Recalculate order total
        order = order_item.order
        order.total_price = sum(item.price * item.quantity for item in order.items.all())
        order.save()
        
    except (ValueError, TypeError):
        messages.error(request, "Invalid quantity specified.")
    
    return redirect('orders:cart_detail')

@login_required
@require_POST
def remove_order_item(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user)
    product_name = order_item.product.name
    order = order_item.order
    
    order_item.delete()
    
    # Recalculate order total
    order.total_price = sum(item.price * item.quantity for item in order.items.all())
    order.save()
    
    messages.success(request, f"{product_name} has been removed from your order.")
    return redirect('orders:cart_detail')

@login_required
@require_POST
def cancel_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    if order.cancel():
        messages.success(request, "Your order has been cancelled successfully.")
    else:
        messages.error(request, "This order cannot be cancelled at this stage.")
    
    return redirect('accounts:order_history')