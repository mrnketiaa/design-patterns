import { InvalidVinError, isValidVin, normalizeVin } from "./vin_validation";

export interface VinRequest {
  readonly vin: string;
}

/** Normalizes and validates raw input, so every VinRequest holds a well-formed VIN. */
export function createVinRequest(value: unknown): VinRequest {
  const vin = normalizeVin(value);
  if (!isValidVin(vin)) throw new InvalidVinError(vin);
  return { vin };
}
