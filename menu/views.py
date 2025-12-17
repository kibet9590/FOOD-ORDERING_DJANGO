# menu/views.py
from django.shortcuts import render, get_object_or_404
from .models import Category, FoodItem

# API imports
from rest_framework import viewsets
from .serializers import CategorySerializer, FoodItemSerializer


# --------------------
# TEMPLATE VIEWS
# --------------------

from django.shortcuts import render
from .models import Category, FoodItem

def home(request):
    categories = Category.objects.all()
    featured_items = FoodItem.objects.filter(is_featured=True, available=True)
    return render(request, "menu/home.html", {
        "categories": categories,
        "featured_items": featured_items
    })
# def home(request):
#     categories = Category.objects.all()
#     featured_items = FoodItem.objects.all()[:6]  # Show top 6 items as featured
#     return render(request, "menu/home.html", {
#         "categories": categories,
#         "featured_items": featured_items
#     })


def menu_list(request):
    """
    Full menu listing grouped by category.
    """
    categories = Category.objects.prefetch_related("items").all()
    return render(request, "menu/menu_list.html", {"categories": categories})


def item_detail(request, pk):
    """
    Single menu item page.
    """
    item = get_object_or_404(FoodItem, pk=pk, available=True)
    return render(request, "menu/item_detail.html", {"item": item})


# --------------------
# API VIEWS
# --------------------

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class FoodItemViewSet(viewsets.ModelViewSet):
    queryset = FoodItem.objects.filter(available=True)
    serializer_class = FoodItemSerializer
