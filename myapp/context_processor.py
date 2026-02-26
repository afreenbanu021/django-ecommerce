from .models import Category, Cart, Wishlist
from django.db.models import Sum


def category_menu(request):
    categories = Category.objects.all()
    return {'categories': categories}


def cart_count(request):
    if request.user.is_authenticated:
        count = Cart.objects.filter(user=request.user).aggregate(
            total=Sum('qty')
        )['total'] or 0
    else:
        count = 0

    return {'cart_count': count}


def favourite_count(request):
    if request.user.is_authenticated:
        count = Wishlist.objects.filter(user=request.user).count()
    else:
        count = 0
    return {'favourite_count': count}
