from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'vendor', 'description', 'quantity', 'slug', 'category', 'original_price', 'price', 'offer_percentage', 'is_special_offer', 'stock', 'image', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('category', 'is_special_offer')
    search_fields = ('name', 'description')

