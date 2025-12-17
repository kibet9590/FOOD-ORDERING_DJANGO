import base64
from datetime import datetime
import requests
from django.conf import settings

class MpesaClient:

    def __init__(self):
        self.consumer_key = settings.MPESA_CONSUMER_KEY
        self.consumer_secret = settings.MPESA_CONSUMER_SECRET
        self.shortcode = settings.MPESA_SHORTCODE  # Lipa Na M-Pesa shortcode
        self.passkey = settings.MPESA_PASSKEY
        self.env = "sandbox"  # change to 'production' in prod
        self.base_url = "https://sandbox.safaricom.co.ke" if self.env=="sandbox" else "https://api.safaricom.co.ke"
        self.auth_token = self.get_access_token()

    def get_access_token(self):
        url = f"{self.base_url}/oauth/v1/generate?grant_type=client_credentials"
        r = requests.get(url, auth=(self.consumer_key, self.consumer_secret))
        token = r.json().get("access_token")
        return token

    def stk_push(self, phone_number, amount, account_reference="ONLINE FOOD ORDER", description="PAYMENT"):

        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        password_str = self.shortcode + self.passkey + timestamp
        password = base64.b64encode(password_str.encode()).decode()

        payload = {
            "BusinessShortCode": self.shortcode,
            "Password": password,
            "Timestamp": timestamp,
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount,
            "PartyA": phone_number,
            "PartyB": self.shortcode,
            "PhoneNumber": phone_number,
            "CallBackURL": settings.MPESA_CALLBACK_URL,
            "AccountReference": account_reference,
            "TransactionDesc": description
        }

        headers = {"Authorization": f"Bearer {self.auth_token}"}
        r = requests.post(f"{self.base_url}/mpesa/stkpush/v1/processrequest", json=payload, headers=headers)
        return r.json()
