import requests

from adapter import VinDecodeAdapter, VinDecodeRequest, VinDecodeResponse


class NHSTAAdapter(VinDecodeAdapter):
    def __init__(self, nhsta_client: str):
        self.nhsta_client = nhsta_client

    def decode_vin(self, request: VinDecodeRequest) -> VinDecodeResponse:
        url = f"{self.nhsta_client}/{request.vin}?format=json"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        results = response.json().get("Results") or []
        if not results:
            raise ValueError(f"No decode results returned for VIN {request.vin}")

        return self._to_response(request.vin, results[0])

    @staticmethod
    def _to_response(vin: str, data: dict) -> VinDecodeResponse:
        """Map NHTSA's raw result (PascalCase keys, all string values) to our domain model."""
        year = (data.get("ModelYear") or "").strip()
        return VinDecodeResponse(
            vin=data.get("VIN") or vin,
            make=data.get("Make") or "",
            model=data.get("Model") or "",
            year=int(year) if year.isdigit() else 0,
            trim=data.get("Trim") or "",
            bodyClass=data.get("BodyClass") or "",
            driveType=data.get("DriveType") or "",
            fuelTypePrimary=data.get("FuelTypePrimary") or "",
        )