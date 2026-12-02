
from adapter import VinDecodeRequest
from nhsta_adapter import NHSTAAdapter


if __name__ == "__main__":
    client = 'https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues'
    nhsta_adapter = NHSTAAdapter(client)
    print(nhsta_adapter.decode_vin(VinDecodeRequest(vin='3GNDA13D76S000000')))
