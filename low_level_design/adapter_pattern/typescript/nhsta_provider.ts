import { VinAdapter } from "./vin_adapter";
import { VinRequest } from "./vin_request";
import { VinResponse } from "./vin_response";

export class NHTSAProvider implements VinAdapter  {
    
    decodeVin(req: VinRequest): VinResponse {
        throw new Error("Method not implemented.");
    }

}