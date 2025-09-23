from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.db.models import Q
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.db.models import Count

def home(request):
    # Produits en vedette (vous pouvez ajouter un champ "featured" dans le modèle)
    featured_products = Product.objects.filter(in_stock=True).order_by('-created_at')[:1000]
    
    # Nouveaux produits
    new_products = Product.objects.filter(in_stock=True).order_by('-created_at')[:4]
    
    # Toutes les catégories
    categories = Category.objects.all()
    
    # Produits en promotion (si vous ajoutez un champ promotion)
    # discounted_products = Product.objects.filter(discount_price__isnull=False)[:4]
    
    context = {
        'featured_products': featured_products,
        'new_products': new_products,
        'categories': categories,
        # 'discounted_products': discounted_products,
    }
    return render(request, 'home.html', context)
# viws des Products

# Afficher la liste des produits
def product_list(request):
    categories = Category.objects.annotate(product_count=Count('product'))
    products = Product.objects.all()
    total_products = products.count()
    
    context = {
        'categories': categories,
        'products': products,
        'total_products': total_products,
        'title': 'قائمة المنتجات'
    }
    return render(request, 'products/product_list.html', context)

# Vue pour filtrer les produits (optionnel - AJAX)
def filter_products(request):
    if request.method == 'POST' and request.is_ajax():
        category_slug = request.POST.get('category', 'all')
        shape = request.POST.get('shape', 'all')
        
        products = Product.objects.all()
        
        if category_slug != 'all':
            products = products.filter(category__slug=category_slug)
        
        if shape != 'all':
            products = products.filter(shape=shape)
        
        # Rendu du template partiel
        from django.template.loader import render_to_string
        html = render_to_string('products/product_partial.html', {'products': products})
        
        return JsonResponse({
            'html': html,
            'count': products.count()
        })
    
    return JsonResponse({'error': 'Invalid request'})

# views de about Us
def about_us(request):
    context = {
        'title': 'من نحن',
        'content': 'هذا المتجر متخصص في بيع الزليج المغربي التقليدي.'
    }
    return render(request, 'about.html', context)
# views de contact
from django.core.mail import send_mail
from django.http import JsonResponse
from django.contrib import messages
from django.conf import settings

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Prepare email content
        email_subject = f"Zellij Store Contact Message: {subject}"
        email_message = f"""
        New contact message received:
        
        Name: {name}
        Email: {email}
        Phone: {phone or 'Not provided'}
        Subject: {subject}
        
        Message:
        {message}
        
        ---
        This email was sent from the contact form on Zellij Store website.
        """
        
        try:
            # Send email
            send_mail(
                email_subject,
                email_message,
                settings.DEFAULT_FROM_EMAIL,
                ['hechaneabdellah@gmail.com'],  # Your email address
                fail_silently=False,
            )
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'message': 'Thank you! Your message has been sent successfully. We will contact you soon.'
                })
            else:
                messages.success(request, 'Thank you! Your message has been sent successfully. We will contact you soon.')
                
        except Exception as e:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'message': 'An error occurred while sending your message. Please try again.'
                })
            else:
                messages.error(request, 'An error occurred while sending your message. Please try again.')
    
    context = {
        'title': 'Contact Us',
        'content': 'You can reach us via email, phone, or by visiting our workshop in Morocco.'
    }
    return render(request, 'contact.html', context)

# Afficher les détails d'un produit
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    
    # الحصول على منتجات ذات صلة (من نفس الفئة)
    related_products = Product.objects.filter(
        category=product.category
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    
    return render(request, 'products/product_detail.html', context)

def filter_products(request):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Get filter parameters
        category_slug = request.POST.get('category', 'all')
        shape = request.POST.get('shape', 'all')
        price_min = request.POST.get('price_min', 0)
        price_max = request.POST.get('price_max', 100)
        sort = request.POST.get('sort', 'featured')
        
        # Start with all products
        products = Product.objects.filter(in_stock=True)
        
        # Apply category filter
        if category_slug != 'all':
            products = products.filter(category__slug=category_slug)
        
        # Apply shape filter
        if shape != 'all':
            products = products.filter(shape=shape)
        
        # Apply price filter (convert to actual price values)
        # Assuming $0-100 slider corresponds to $0-200 actual prices
        actual_price_min = float(price_min) * 2
        actual_price_max = float(price_max) * 2
        products = products.filter(
            price_per_ft__gte=actual_price_min,
            price_per_ft__lte=actual_price_max
        )
        
        # Apply sorting
        if sort == 'price_asc':
            products = products.order_by('price_per_ft')
        elif sort == 'price_desc':
            products = products.order_by('-price_per_ft')
        elif sort == 'name_asc':
            products = products.order_by('name')
        elif sort == 'name_desc':
            products = products.order_by('-name')
        else:  # featured
            products = products.order_by('-created_at')
        
        # Get total count
        total_count = Product.objects.filter(in_stock=True).count()
        filtered_count = products.count()
        
        # Render products HTML
        html = render_to_string('products/_product_items.html', {
            'products': products
        })
        
        return JsonResponse({
            'html': html,
            'count': filtered_count,
            'total_count': total_count
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)