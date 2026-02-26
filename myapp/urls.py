from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='index'),
    path('products/<slug:Category_slug>/', product_list, name='product_list'),
    path('products/', product_list, name='product_list_all'),
    path('products/<slug:category_slug>/<slug:product_slug>/', product_detail, name='product_detail'),
    path('register', register, name='register'),
    path('login', login_page, name='login'),
    path('logout', logout_page, name='logout'),
    path('addtocart/', add_to_cart, name='addtocart'),
    path('cart/', cart_page, name='cart'),
    path('update_cart/', update_cart, name='update_cart'),
    path('remove_cart/', remove_cart, name='remove_cart'),
    path('remove_Fav/', remove_Fav, name='remove_Fav'),
    path('wishlist/toggle/<int:product_id>/', fav, name='wishlist_toggle'),
    path('wishlist/', wishlist_page, name='wishlist'),
]
