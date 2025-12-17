from django.urls import path, include
from .views import mpesa_callback

app_name = "payments"

urlpatterns = [
    path("callback/", mpesa_callback, name="callback"),

]
