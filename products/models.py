# products/models.py
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name

class Product(models.Model):
    SHAPE_CHOICES = [
        ('square', 'Square'),
        ('hex', 'Hex'),
        ('rectangle', 'Rectangle'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    shape = models.CharField(max_length=20, choices=SHAPE_CHOICES)
    dimensions = models.CharField(max_length=50)  # مثل "8x8"
    thickness = models.CharField(max_length=20, blank=True)
    price_per_ft = models.DecimalField(max_digits=10, decimal_places=2)
    price_per_tile = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    in_stock = models.BooleanField(default=True)
    tiles_per_box = models.IntegerField(default=0)
    ft_per_box = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    lead_time = models.CharField(max_length=100, default="In Stock")
    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')
    is_main = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Image for {self.product.name}"
