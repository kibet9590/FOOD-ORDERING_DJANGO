from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from menu.models import FoodItem
from .models import Cart, CartItem
from .forms import AddToCartForm


@login_required
def add_to_cart(request, item_id):
    item = get_object_or_404(FoodItem, id=item_id)

    if request.method == "POST":
        form = AddToCartForm(request.POST)

        if form.is_valid():
            quantity = form.cleaned_data['quantity']

            cart, created = Cart.objects.get_or_create(user=request.user)

            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                menu_item=item
            )

            cart_item.quantity += quantity
            cart_item.save()

            return redirect('cart:view_cart')

    else:
        form = AddToCartForm()

    return render(request, "cart/add_to_cart.html", {
        "item": item,
        "form": form
    })


@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.cartitem_set.all()

    return render(request, 'cart/cart.html', {
        'cart': cart,
        'items': items,
        'total': cart.total_price()
    })


@login_required
def remove_item(request, item_id):
    cart = get_object_or_404(Cart, user=request.user)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    item.delete()
    return redirect('cart:view_cart')
