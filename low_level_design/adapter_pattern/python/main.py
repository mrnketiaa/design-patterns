from decimal import Decimal
from low_level_design.adapter_pattern.python.stripe_ext_sdk import StripeSDK
from low_level_design.adapter_pattern.python.stripe_adapter import StripePaymentAdapter
from low_level_design.adapter_pattern.python.payment import PaymentRequest



if __name__ == "__main__":

    # Create an instance of the Stripe SDK
    stripe_sdk = StripeSDK()

    # Create an instance of the StripeAdapter
    stripe_adapter = StripePaymentAdapter(stripe_sdk)
    print(stripe_adapter)

    # Create a payment request
    payment_request = PaymentRequest(amount=Decimal("100.00"))

    # Charge the payment using the adapter
    response = stripe_adapter.charge(payment_request)

    # Print the response
    print(f"Transaction ID: {response.transaction_id}, Successful: {response.successful}")