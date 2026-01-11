import stripe
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Bill

stripe.api_key = settings.STRIPE_SECRET_KEY


# -----------------------
# BILL LIST
# -----------------------
@login_required
def bills(request):
    bills = Bill.objects.filter(patient=request.user)
    return render(request, 'billing/bills.html', {'bills': bills})


# -----------------------
# BILL DETAIL
# -----------------------
@login_required
def bill_detail(request, bill_id):
    bill = get_object_or_404(
        Bill,
        id=bill_id,
        patient=request.user
    )
    return render(request, 'billing/bill_detail.html', {'bill': bill})


# -----------------------
# STRIPE PAYMENT
# -----------------------
@login_required
def stripe_pay(request, bill_id):
    bill = get_object_or_404(
        Bill,
        id=bill_id,
        patient=request.user,
        status='Pending'
    )

    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'inr',
                'product_data': {
                    'name': f'Hospital Bill #{bill.id}',
                },
                'unit_amount': int(bill.amount * 100),
            },
            'quantity': 1,
        }],
        mode='payment',

        # ✅ PASS BILL ID
        success_url=request.build_absolute_uri(
            f'/billing/success/{bill.id}/'
        ),
        cancel_url=request.build_absolute_uri('/billing/'),
    )

    return redirect(session.url, code=303)


# -----------------------
# PAYMENT SUCCESS
# -----------------------
@login_required
def payment_success(request, bill_id):
    bill = get_object_or_404(
        Bill,
        id=bill_id,
        patient=request.user
    )

    bill.status = 'Paid'
    bill.save()

    return render(request, 'billing/payment_success.html', {
        'bill': bill
    })
