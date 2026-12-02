import type { VinRequest } from "./vin_request";
import type { VinResponse } from "./vin_response";

/**
 * (Target) - the interface our app depends on.
 * Each VIN data provider (NHTSA, etc.) gets its own adapter implementing this,
 * so callers never see a provider's raw API shape.
 */
export interface VinAdapter {
  decodeVin(req: VinRequest): Promise<VinResponse>;
}
