import type { VinAdapter } from "./vin_adapter";
import type { VinRequest } from "./vin_request";
import type { VinResponse } from "./vin_response";

/** Raw NHTSA DecodeVinValues result: PascalCase keys, every value a string ("" when unknown). */
interface NhtsaApiResult {
  readonly VIN?: string;
  readonly Make?: string;
  readonly Model?: string;
  readonly ModelYear?: string;
  readonly Trim?: string;
  readonly BodyClass?: string;
  readonly DriveType?: string;
  readonly FuelTypePrimary?: string;
}

interface NhtsaApiResponse {
  readonly Results?: NhtsaApiResult[];
}

/**
 * (Adapter) - wraps the NHTSA vPIC API (the adaptee) behind VinAdapter,
 * translating our VinRequest into its URL and its raw result into our VinResponse.
 */
export class NhtsaAdapter implements VinAdapter {
  private readonly nhtsaClient: string;

  constructor(nhtsaClient: string) {
    // Strip any trailing slash so URL construction stays predictable
    this.nhtsaClient = nhtsaClient.replace(/\/+$/, "");
  }

  async decodeVin(request: VinRequest): Promise<VinResponse> {
    const encodedVin = encodeURIComponent(request.vin.trim());
    const url = `${this.nhtsaClient}/${encodedVin}?format=json`;

    const response = await fetch(url, {
      signal: AbortSignal.timeout(10_000),
    });

    if (!response.ok) {
      throw new Error(
        `NHTSA decode request failed with status ${response.status} (${response.statusText})`
      );
    }

    const payload = (await response.json()) as NhtsaApiResponse;
    const results = payload.Results ?? [];

    if (results.length === 0) {
      throw new Error(`No decode results returned for VIN ${request.vin}`);
    }

    return this.toResponse(request.vin, results[0]);
  }

  private toResponse(vin: string, raw: NhtsaApiResult): VinResponse {
    const year = Number.parseInt(raw.ModelYear ?? "", 10);
    return {
      vin: text(raw.VIN) ?? vin,
      make: text(raw.Make),
      model: text(raw.Model),
      year: Number.isNaN(year) ? null : year,
      trim: text(raw.Trim),
      // NHTSA packs synonyms into one field, e.g. "4WD/4-Wheel Drive/4x4": keep the first.
      bodyClass: text(beforeSlash(raw.BodyClass)),
      driveType: text(beforeSlash(raw.DriveType)),
      fuelTypePrimary: text(raw.FuelTypePrimary),
    };
  }
}

/** NHTSA uses "" for unknown values; our model uses null. */
function text(value: string | undefined): string | null {
  const trimmed = value?.trim();
  return trimmed ? trimmed : null;
}

function beforeSlash(value: string | undefined): string | undefined {
  return value?.split("/")[0];
}
