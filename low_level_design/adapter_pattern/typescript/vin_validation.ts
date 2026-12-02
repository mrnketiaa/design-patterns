export const VIN_LENGTH = 17;

// 17 chars, digits and capital letters, excluding I, O and Q (ISO 3779).
const VIN_PATTERN = /^[A-HJ-NPR-Z0-9]{17}$/;

export class InvalidVinError extends Error {
  constructor(readonly vin: string) {
    super(`Invalid VIN "${vin}": expected ${VIN_LENGTH} characters (A-Z, 0-9, excluding I, O, Q).`);
    this.name = "InvalidVinError";
  }
}

/** Strips whitespace and upper-cases. Does not truncate, so over-long input fails validation. */
export function normalizeVin(value: unknown): string {
  if (typeof value !== "string") return "";
  return value.replace(/\s+/g, "").toUpperCase();
}

export function isValidVin(vin: string): boolean {
  return VIN_PATTERN.test(vin);
}
