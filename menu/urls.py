# menu/urls.py
from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

app_name = "menu"

# API router
router = DefaultRouter()
router.register("categories", views.CategoryViewSet)
router.register("items", views.FoodItemViewSet)

urlpatterns = [
    path("", views.home, name="menu"),
    # path("menu/", views.menu_view, name="menu"),
    path("item/<int:pk>/", views.item_detail, name="item_detail"),
    path('menu/', views.menu_list, name='menu_list'),

    # API
    path("api/", include(router.urls)),
]
