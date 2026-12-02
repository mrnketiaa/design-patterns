/** Our domain model: provider-agnostic, camelCase, missing values are null. */
export interface VinResponse {
  readonly vin: string;
  readonly make: string | null;
  readonly model: string | null;
  readonly year: number | null;
  readonly trim: string | null;
  readonly bodyClass: string | null;
  readonly driveType: string | null;
  readonly fuelTypePrimary: string | null;
}
