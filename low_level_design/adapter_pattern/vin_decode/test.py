import requests,json;
# url = 'https://vpic.nhtsa.dot.gov/api/vehicles/GetModelsForMakeId/440?format=json'
url = 'https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/3GNDA13D76S000000?format=json'
r = requests.get(url)
print(r.text)