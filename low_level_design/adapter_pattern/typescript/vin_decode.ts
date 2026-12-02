import { NhtsaAdapter } from "./nhsta_provider";
import type { VinAdapter } from "./vin_adapter";
import { createVinRequest } from "./vin_request";

const NHTSA_DECODE_URL = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues";

// The client depends only on VinAdapter; swapping providers means swapping this one line.
const decoder: VinAdapter = new NhtsaAdapter(NHTSA_DECODE_URL);

decoder
  .decodeVin(createVinRequest("3GNDA13D76S000000"))
  .then((vehicle) => console.log(vehicle))
  .catch((err: unknown) => console.error(err instanceof Error ? err.message : err));
