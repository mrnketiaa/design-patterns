from decimal import Decimal

from low_level_design.adapter_pattern.python.payment import PaymentGateway, PaymentRequest, PaymentResponse
from low_level_design.adapter_pattern.python.stripe_ext_sdk import StripeSDK

class StripePaymentAdapter(PaymentGateway):
     def __init__(self, stripe_sdk: StripeSDK):
         self.stripe_sdk = stripe_sdk
 
     def charge(self, payment_req: PaymentRequest) -> PaymentResponse:
         amount = payment_req.amount

         # Convert amount to cents
         cents = int( amount * 100)
         currency = "usd"  # Assuming USD for simplicity
         
         # Use the Stripe SDK to create a payment
         response = self.stripe_sdk.create_payment(cents, currency)
         
         # Map the response to PaymentResponse
         transaction_id = response.get("id", "")
         successful = response.get("status") == "succeeded"
         
         return PaymentResponse(transaction_id=transaction_id, 
                                successful=successful) # type: ignore