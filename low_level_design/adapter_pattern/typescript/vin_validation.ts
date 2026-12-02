import { VinRequest } from "./vin_request";

const VIN_LENGTH = 17;

export function normalizeVin(value: unknown): string {
  if(typeof value !== "string") return "";
  return value.slice(0, VIN_LENGTH)?.toUpperCase().replace(/\s+/g, "") ?? "";
}

export function readString(record: Record<string, unknown>, key: string): string {
  const value = record[key];
  return typeof value === "string" ? value.trim() : "";
}

export function beforeSlash(value: string): string {
  const index = value.indexOf("/");
  return index < 0 ? value : value.slice(0, index).trim();
}

export function nullable(value: string): string | null {
  return value ? value : null;
}
