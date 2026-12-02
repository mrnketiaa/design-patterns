import { VinRequest } from "./vin_request";
import { VinResponse } from "./vin_response";

export interface VinAdapter{
    decodeVin(req: VinRequest): VinResponse;
}