import type { Core } from '../core.js';
import type { CodecVersion, DeployResult, DeviceType, QuantityMapping } from '../types.js';

export class DeviceTypes {
  constructor(private readonly core: Core) {}

  /** This org's types and the ones Pulzr publishes. */
  async list(opts: { signal?: AbortSignal } = {}): Promise<DeviceType[]> {
    const page = await this.core.call('get', '/api/v1/device-types', undefined, opts);
    return page.result;
  }

  /** Codec history, newest first. */
  async versions(deviceTypeId: string, opts: { signal?: AbortSignal } = {}): Promise<CodecVersion[]> {
    const page = await this.core.call('get', '/api/v1/device-types/{deviceTypeId}/versions', { deviceTypeId }, opts);
    return page.result;
  }

  /**
   * Make a codec commit live: into a LoRaWAN device profile, or for a
   * Bluetooth type into the beacon decoder (no profile). The newest commit
   * unless `commit` names one. Org admin.
   */
  deploy(
    deviceTypeId: string,
    input: { deviceProfileId?: string; commit?: string } = {},
    opts: { signal?: AbortSignal } = {},
  ): Promise<DeployResult> {
    return this.core.call('post', '/api/v1/device-types/{deviceTypeId}/deploy', { deviceTypeId }, { ...opts, body: input });
  }

  /** Map fields to quantities; `null` removes a mapping. Org admin. */
  setQuantities(deviceTypeId: string, mapping: QuantityMapping, opts: { signal?: AbortSignal } = {}): Promise<DeviceType> {
    return this.core.call('put', '/api/v1/device-types/{deviceTypeId}/quantities', { deviceTypeId }, { ...opts, body: mapping });
  }

  /**
   * Declare text values the codec has renamed, `{ type: { OLD: 'NEW' } }`, so
   * filters match uplinks stored under either spelling. Replaces the whole
   * set; `null` clears it. Org admin.
   */
  setValueAliases(
    deviceTypeId: string,
    aliases: Record<string, Record<string, string>> | null,
    opts: { signal?: AbortSignal } = {},
  ): Promise<DeviceType> {
    return this.core.call('patch', '/api/v1/device-types/{deviceTypeId}', { deviceTypeId }, { ...opts, body: { valueAliases: aliases } });
  }
}
