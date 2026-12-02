class StripeSDK:

    def create_payment(self, cents: int, currency: str) -> dict:
        # Simulate a payment creation process
        return {
            "id": "txn_123456789",
            "status": "succeeded"
        }