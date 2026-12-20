import requests


class PaymentGateway:

    class ZarinPal:
        """
        Zarinapl payment gateway
        """

        def __init__(self, merchant_id: str, mode: str = "sandbox"):
            self.merchant_id = merchant_id

            if mode not in ("sandbox", "production"):
                raise ValueError("Invalid mode")

            if mode == "sandbox":
                self.base_url = "https://sandbox.zarinpal.com/pg"
            else:
                self.base_url = "https://payment.zarinpal.com/pg"

            self.request_url = f"{self.base_url}/v4/payment/request.json"
            self.start_url = f"{self.base_url}/StartPay/"
            self.verify_url = f"{self.base_url}/v4/payment/verify.json"

        def _post(self, url: str, data: dict):
            response = requests.post(
                url,
                json=data,
                headers={
                    "accept": "application/json",
                    "content-type": "application/json",
                },
                timeout=20,
            )

            response.raise_for_status()
            return response.json()

        def request_payment(
            self, amount: int, description: str, callback_url: str, metadata: dict = {}
        ):
            if not isinstance(amount, int) or amount <= 0:
                raise ValueError("Amount must be a positive integer")

            data = {
                "merchant_id": self.merchant_id,
                "amount": amount,
                "description": description,
                "callback_url": callback_url,
                "metadata": metadata,
            }

            result = self._post(self.request_url, data)
            payment_data = result.get("data", {})

            if payment_data.get("code") != 100:
                raise Exception(result.get("errors") or payment_data)

            authority = payment_data["authority"]

            return {"authority": authority, "payment_url": self.start_url + authority}

        def verify_payment(self, authority, amount):
            data = {
                "merchant_id": self.merchant_id,
                "amount": amount,
                "authority": authority,
            }

            result = self._post(self.verify_url, data)
            payment_data = result.get("data", {})

            return {
                "success": payment_data.get("code") in (100, 101),
                "code": payment_data.get("code"),
                "ref_id": payment_data.get("ref_id"),
                "data": payment_data,
            }
