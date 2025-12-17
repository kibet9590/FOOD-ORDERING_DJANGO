from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .models import MpesaTransaction
from orders.models import Order

@csrf_exempt
def mpesa_callback(request):

    try:
        data = json.loads(request.body.decode("utf-8"))
        body = data.get("Body", {}).get("stkCallback", {})
        checkout_request_id = body.get("CheckoutRequestID")
        result_code = body.get("ResultCode")
        result_desc = body.get("ResultDesc")
        callback_metadata = body.get("CallbackMetadata", {})
        amount = 0
        receipt = ""

        if callback_metadata:
            items = callback_metadata.get("Item", [])
            for it in items:
                if it.get("Name") == "Amount":
                    amount = it.get("Value")
                if it.get("Name") == "MpesaReceiptNumber":
                    receipt = it.get("Value")

        # Update transaction
        try:
            tx = MpesaTransaction.objects.get(checkout_request_id=checkout_request_id)
            tx.status = "SUCCESS" if result_code == 0 else "FAILED"
            tx.result_code = result_code
            tx.result_desc = result_desc
            tx.receipt_number = receipt
            tx.amount = amount
            tx.save()

            # Mark order as PAID
            try:
                order = Order.objects.get(order_number=tx.user.orders.latest("created_at").order_number)
                if result_code == 0:
                    order.status = Order.STATUS_PAID
                    order.save()
            except Exception:
                pass

        except MpesaTransaction.DoesNotExist:
            # Log unknown transaction
            MpesaTransaction.objects.create(
                checkout_request_id=checkout_request_id,
                phone_number="UNKNOWN",
                amount=amount,
                status="FAILED",
                result_code=result_code,
                result_desc=result_desc,
                receipt_number=receipt
            )

        return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})

    except Exception as ex:
        return JsonResponse({"ResultCode": 1, "ResultDesc": str(ex)})
