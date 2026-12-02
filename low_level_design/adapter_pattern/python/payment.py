from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal

@dataclass
class PaymentResponse:
    transaction_id: str
    successful: bool

@dataclass
class PaymentRequest:
    amount: Decimal


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, payment_req: PaymentRequest) -> PaymentResponse:
        """handles the payment process and returns a PaymentResponse"""