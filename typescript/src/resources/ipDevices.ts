import type { Answer } from '../core.js';
import type { Core } from '../core.js';

export type IpDeviceSettings = Answer<'/api/v1/ip-devices/{devEui}/settings', 'get'>;

export class IpDevices {
  constructor(private readonly core: Core) {}

  /** The settings the device last reported, its type's schema, and what the caller may change. */
  settings(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<IpDeviceSettings> {
    return this.core.call('get', '/api/v1/ip-devices/{devEui}/settings', { devEui }, opts);
  }

  /** Send a settings.set command; the device's answer lands on the returned command row. */
  proposeSettings(devEui: string, values: Record<string, unknown>, input: { actor?: string } = {}, opts: { signal?: AbortSignal } = {}): Promise<Record<string, any>> {
    return this.core.call('post', '/api/v1/ip-devices/{devEui}/settings', { devEui }, { ...opts, body: { values, ...input } });
  }
}
