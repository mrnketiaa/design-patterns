from decimal import Decimal

from low_level_design.adapter_pattern.python.payment import PaymentGateway, PaymentRequest, PaymentResponse


class CheckoutService:

    def __init__(self, payment_gateway: PaymentGateway):
        self.payment_gateway = payment_gateway

    def checkout(self, payment_req: PaymentRequest) -> PaymentResponse:

        res =  self.payment_gateway.charge(payment_req)

        if not res.successful:
            raise Exception("Payment failed")

        return res 