import type { Core } from '../core.js';
import { seg } from '../util.js';

export interface IpDeviceSettings {
  values: Record<string, unknown>;
  reportedAt: string | null;
  version: number | null;
  by: string | null;
  schema: Record<string, any>;
  /** Keys the caller may propose a change to. */
  editable: string[];
}

export class IpDevices {
  constructor(private readonly core: Core) {}

  /** The settings the device last reported, its type's schema, and what the caller may change. */
  settings(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<IpDeviceSettings> {
    return this.core.request('GET', `/api/v1/ip-devices/${seg(devEui)}/settings`, opts);
  }

  /** Send a settings.set command; the device's answer lands on the returned command row. */
  proposeSettings(devEui: string, values: Record<string, unknown>, input: { actor?: string } = {}, opts: { signal?: AbortSignal } = {}): Promise<Record<string, any>> {
    return this.core.request('POST', `/api/v1/ip-devices/${seg(devEui)}/settings`, { ...opts, body: { values, ...input } });
  }
}
