# orders/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from decimal import Decimal

from requests import Response

from .models import Order, OrderItem

# Attempt to import cart models in a tolerant way
try:
    from cart.models import Cart, CartItem
except Exception:
    Cart = None
    CartItem = None

# Attempt to import Mpesa client (payments app)
try:
    from payments.mpesa import MpesaClient
except Exception:
    MpesaClient = None

@login_required
def checkout_page(request):
    """
    Show the checkout page with cart summary and a checkout form (phone & location).
    """
    user = request.user
    # Try to get cart items from different possible cart implementations
    cart_items = []
    total = Decimal("0.00")

    if Cart and CartItem:
        try:
            cart = Cart.objects.get(user=user)
            cart_items = list(cart.cartitem_set.all())
        except Cart.DoesNotExist:
            cart_items = []
    else:
        # Fallback: attempt to find CartItem referencing FoodItem or MenuItem
        try:
            fallback_items = CartItem.objects.filter(cart__user=user)
            cart_items = list(fallback_items)
        except Exception:
            cart_items = []

    # Compute total defensively (support different field names on CartItem)
    for ci in cart_items:
        # possible attribute names: menu_item, menu_item, item, food_item, menu_item
        item_obj = getattr(ci, "menu_item", None) or getattr(ci, "item", None) or getattr(ci, "food_item", None) or getattr(ci, "menuitem", None)
        price = getattr(item_obj, "price", None)
        qty = getattr(ci, "quantity", 1)
        try:
            line = Decimal(price) * int(qty)
        except Exception:
            line = Decimal("0.00")
        total += line

    # Prefill phone/location from profile if present
    profile = getattr(user, "profile", None)
    phone_prefill = getattr(profile, "phone", "") if profile else ""
    location_prefill = getattr(profile, "location", "") if profile else ""

    return render(request, "orders/checkout.html", {
        "items": cart_items,
        "total": total,
        "phone": phone_prefill,
        "location": location_prefill,
    })


@login_required
def create_order(request):
    """
    POST endpoint that converts the user's cart into an Order, clears the cart,
    and initiates an STK push (if MpesaClient is available).
    """
    global mpesa_response
    if request.method != "POST":
        return redirect("orders:checkout")

    user = request.user
    phone = request.POST.get("phone", "").strip()
    location = request.POST.get("location", "").strip()

    # Gather cart items (same logic as checkout_page)
    cart_items = []
    if Cart and CartItem:
        try:
            cart = Cart.objects.get(user=user)
            cart_items = list(cart.cartitem_set.all())
        except Cart.DoesNotExist:
            cart_items = []
    else:
        try:
            cart_items = list(CartItem.objects.filter(cart__user=user))
        except Exception:
            cart_items = []

    if not cart_items:
        messages.error(request, "Your cart is empty.")
        return redirect("cart:view_cart")

    total = Decimal("0.00")
    # calculate total and prepare order items
    order_items_data = []
    for ci in cart_items:
        item_obj = getattr(ci, "menu_item", None) or getattr(ci, "item", None) or getattr(ci, "food_item", None)
        name = getattr(item_obj, "name", str(item_obj))
        price = getattr(item_obj, "price", 0)
        qty = getattr(ci, "quantity", 1)
        try:
            line = Decimal(price) * int(qty)
        except Exception:
            line = Decimal("0.00")
        total += line
        order_items_data.append({"name": name, "price": Decimal(price), "quantity": int(qty)})

    # Create order
    order = Order.objects.create(
        user=user,
        total_amount=total,
        phone=phone,
        location=location
    )

    # Create OrderItem records
    for it in order_items_data:
        OrderItem.objects.create(order=order, name=it["name"], price=it["price"], quantity=it["quantity"])

    # Clear cart
    try:
        if Cart and CartItem:
            cart.cartitem_set.all().delete()
        else:
            CartItem.objects.filter(cart__user=user).delete()
    except Exception:
        # best-effort
        pass

    # Initiate STK push if MpesaClient available
    # mpesa_response = None

    if MpesaClient:
        try:
            mpesa = MpesaClient()
            # Normalize phone (expect 2547xxxxxxxx)
            phone_normalized = phone
            if phone.startswith("0"):
                phone_normalized = "254" + phone[1:]
            elif phone.startswith("+"):
                phone_normalized = phone.replace("+", "")
            # Daraja expects integer amount (KES)
            amount_int = int(total)
            account_ref = str(order.order_number)
            description = f"Payment for order {order.order_number}"
            mpesa_response = mpesa.stk_push(phone_number=phone_normalized, amount=amount_int, account_reference=account_ref, description=description)
            # You should save checkout_request_id & merchant_request_id from mpesa_response if present.
        except Exception as ex:
            mpesa_response = {"error": str(ex)}
    return redirect("orders:payment_pending", order_id=order.id)

    # Render success page (shows order number and mpesa response)
    # return render(request, "orders/success.html", {"order": order, "mpesa_resp": mpesa_response})

@login_required
def payment_pending(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "orders/payment_pending.html", {"order": order})

@login_required
def order_success(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, "orders/success.html", {"order": order})


@login_required
def track_order(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, "orders/track.html", {"order": order})
from django.http import JsonResponse

@login_required
def order_status_api(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return JsonResponse({"status": order.status})
@login_required
def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "orders/payment_success.html", {"order": order})
