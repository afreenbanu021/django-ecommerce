import django.db.models.deletion
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, request
from .models import Category, Product, Cart, Wishlist
from django.contrib.auth.decorators import login_required  
from django.contrib import messages
from .form import CustomUserForm
from django.contrib.auth import authenticate, login, logout
import json
from pip._vendor.rich import status
from django.db.models import F
from django.db.models import Sum


def index(request):
    products = Product.objects.all()
    return render(request, 'Home.html', {'products': products})


def product_list(request, Category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.all()
    if Category_slug:
        category = Category.objects.get(slug=Category_slug)
        products = products.filter(category=category)
        product_count = products.count()
        return render(request, 'product/list.html', {'category': category, 'products': products, 'product_count':product_count})


def register(request):
    form = CustomUserForm()
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'successfully regiester you can login now...')
            return redirect('login')
        else:
            print(form.errors)        
    else:
        form = CustomUserForm()
    return render(request, 'register.html', {'form':form})


def login_page(request):
    if request.user.is_authenticated:
        return redirect('index')
    else:
        if request.method == "POST":
            name = request.POST.get('username')
            psd = request.POST.get('password')
            user = authenticate(request, username=name, password=psd)    
            if user is not None:
                login(request, user)
                messages.success(request, 'successfully logged in')
                return redirect('index')
            else:
                messages.error(request, "invalid username and password")
                return redirect('login')
    return render(request, 'login.html')


def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, "logout success")
        return redirect('index')

    
def product_detail(request, category_slug, product_slug):
    product = get_object_or_404(Product, slug=product_slug)
    category = product.category
    return render(request, 'product/product_detail.html', {'product': product, 'category': category})


def add_to_cart(request):
    if request.headers.get('x-requested-with') != 'XMLHttpRequest':
        return JsonResponse({"status":"error", "message":"invalid access"}, status=400)
    if not request.user.is_authenticated:
        return JsonResponse({"status":"error: ", "message":" login to addtocart"}, status=401)
    try:
        data = json.loads(request.body)
        quantity = int(data.get('quantity'))
        slug = data.get('slug')        
        if quantity <= 0:
            return JsonResponse({"status":"error", "message":"quantity must be atleast 1"}, status=400)
        try:
            product = Product.objects.get(slug=slug)
        except Product.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Product not found'}, status=404)
        cart_item, created = Cart.objects.get_or_create(user=request.user, product=product, defaults={'qty':quantity})
        if not created:
            cart_item.qty += quantity
            cart_item.save()
        cart_count = Cart.objects.filter(user=request.user).aggregate(
            total=Sum('qty')
        )['total'] or 0
        return JsonResponse({'status': 'success', 'message': 'Product added to cart', 'qty': cart_item.qty, 'cart_count': cart_count})
    except ValueError as ve:
        return JsonResponse({'status': 'error', 'message': str(ve)}, status=400)
    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)


def cart_page(request):
    if not request.user.is_authenticated:
        return redirect('login')
    cart_item = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.qty for item in cart_item)    
    return render(request, "cart.html", {"cart_item":cart_item, "total":total})


def update_cart(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = json.loads(request.body)
        cart_id = data['cart_id']
        action = data['action']        
        cart = Cart.objects.get(id=cart_id, user=request.user)
        if action == 'plus':
            cart.qty += 1
        elif action == 'minus' and cart.qty > 1:
            cart.qty -= 1
            
        cart.save()
        return JsonResponse({'status':'success'})

    
def remove_cart(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = json.loads(request.body)
        Cart.objects.filter(id=data['cart_id'], user=request.user).delete()
        return JsonResponse({'status':'removed'})


def remove_Fav(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = json.loads(request.body)
        Wishlist.objects.filter(id=data['cart_id'], user=request.user).delete()
        return JsonResponse({'status':'removed'})


def fav(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, id=product_id)

        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product
        )

        if not created:
            wishlist_item.delete()
            return JsonResponse({'status': 'removed'})

        return JsonResponse({'status': 'added'})

    return JsonResponse({'error': 'Invalid request'}, status=400)


def wishlist_page(request):
    if not request.user.is_authenticated:
        return redirect('login')
    else:
        items = Wishlist.objects.filter(user=request.user)
    return render(request, 'wishlist.html', {'items': items})

