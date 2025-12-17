# orders/urls.py
from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("checkout/", views.checkout_page, name="checkout"),
    path("create/", views.create_order, name="create"),
    path("success/<str:order_number>/", views.order_success, name="success"),
    path("track/<str:order_number>/", views.track_order, name="track"),
    path("payment-pending/<int:order_id>/", views.payment_pending, name="payment_pending"),
    path("status/<int:order_id>/", views.order_status_api, name="order_status_api"),
    path("success/<int:order_id>/", views.payment_success, name="payment_success"),

]
# from django.urls import path
# from . import views
#
# app_name = "orders"
#
# urlpatterns = [
#     path("payment-pending/<int:order_id>/", views.payment_pending, name="payment_pending"),
#     path("status/<int:order_id>/", views.order_status_api, name="order_status_api"),
#     path("success/<int:order_id>/", views.payment_success, name="payment_success"),
# ]
