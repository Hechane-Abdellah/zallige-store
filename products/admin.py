# products/admin.py
from django.contrib import admin
from .models import Category, Product, ProductImage

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'shape', 'price_per_ft', 'in_stock']
    list_filter = ['category', 'shape', 'in_stock']
    search_fields = ['name', 'description']
    inlines = [ProductImageInline]

admin.site.register(Category)