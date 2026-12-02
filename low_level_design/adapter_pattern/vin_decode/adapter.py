

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class VinDecodeRequest:
    vin: str

@dataclass
class VinDecodeResponse:
    vin: str
    make: str
    model: str
    year: int
    trim: str
    bodyClass: str
    driveType: str
    fuelTypePrimary: str


class VinDecodeAdapter(ABC):
    @abstractmethod
    def decode_vin(self, request: VinDecodeRequest) -> VinDecodeResponse:
        """Handle the VIN decode request and return the response."""