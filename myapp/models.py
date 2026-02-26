from django.db import models
from django.contrib.auth.models import User
import os
import datetime


def getFileName(request, filename):
    now_time = datetime.datetime.now().strftime("%Y%m%d%H:%M:%S")
    new_filename = "%s%s" % (now_time, filename)
    return os.path.join('uploads/', new_filename)


class Category(models.Model): 
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)    

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200, null=False, blank=False)
    vendor = models.CharField(max_length=200, null=True, blank=True)
    slug = models.SlugField(unique=True, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    quantity = models.IntegerField(null=True, blank=True, default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)    
    offer_percentage = models.IntegerField(default=0)
    is_special_offer = models.BooleanField(default=False)
    trending = models.BooleanField(default=False, help_text="0-nottrending, 1-trending")
    stock = models.PositiveIntegerField(default=0, null=True, blank=True)
    image = models.ImageField(upload_to='getFileName', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def discounted_price (self):
        return self.price * (100 - self.offer_percentage) / 100

    def __str__(self):
        return self.name

    
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    qty = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)    
    
    def __str__(self):
        return f"{self.user} - {self.product}"

    
class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey('Product', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)    
    
    class Meta:
        unique_together = ('user', 'product')
    
    def __str__(self):
        return f"{self.user} - {self.product}"
