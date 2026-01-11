from django.urls import path
from . import views

urlpatterns = [
    path('', views.bills, name='billing'),
    path('<int:bill_id>/', views.bill_detail, name='bill_detail'),

    # ✅ STRIPE PAYMENT
    path('pay/<int:bill_id>/', views.stripe_pay, name='stripe_pay'),

    # ✅ SUCCESS
    path('success/<int:bill_id>/', views.payment_success, name='payment_success'),
]

