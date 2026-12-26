import type { Answer } from '../core.js';
import type { Core } from '../core.js';
import type {
  ClaimInput,
  ClaimResult,
  DeviceCommands,
  DeviceTransfer,
  DeviceDetail,
  DeviceHealthList,
  DeviceReadings,
  DownlinkInput,
  ProvisionInput,
  ProvisionResult,
  QueuedDownlink,
  RegistryEntry,
  RegistryLabel,
  RegistryRow,
  SentCommand,
  TransferOffer,
  TransferStatus,
  Window,
} from '../types.js';
import { base64 } from '../util.js';
import type { DeviceLocation } from './radio.js';

export class Devices {
  constructor(private readonly core: Core) {}

  /** Every device that has reported, with whether it is online by its
   *  application's threshold. */
  list(opts: { signal?: AbortSignal } = {}): Promise<DeviceHealthList> {
    return this.core.call('get', '/api/v1/data/devices/health', undefined, opts);
  }

  get(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<DeviceDetail> {
    return this.core.call('get', '/api/v1/data/devices/{devEui}', { devEui }, opts);
  }

  /** Where a device is: its own fix, a position solved from the gateways
   *  that heard it (with `accuracyM` and `method`), or its gateway's. */
  location(devEui: string, query: { history?: number } = {}, opts: { signal?: AbortSignal } = {}): Promise<DeviceLocation> {
    return this.core.call('get', '/api/v1/devices/{devEui}/location', { devEui }, { ...opts, query: { ...query } });
  }

  /** Set where a device is by hand: a sensor mounted at a bay. Below the
   *  device's own fix, above a solved or gateway position. */
  setLocation(
    devEui: string,
    input: { latitude: number; longitude: number },
    opts: { signal?: AbortSignal } = {},
  ): Promise<DeviceLocation> {
    return this.core.call('put', '/api/v1/devices/{devEui}/location', { devEui }, { ...opts, body: input });
  }

  /** Clear a hand-set position. */
  clearLocation(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<void> {
    return this.core.call('delete', '/api/v1/devices/{devEui}/location', { devEui }, opts);
  }

  /** Recent uplinks: canonical readings beside the codec's raw fields. */
  readings(
    devEui: string,
    query: { from?: Window; limit?: number } = {},
    opts: { signal?: AbortSignal } = {},
  ): Promise<DeviceReadings> {
    return this.core.call('get', '/api/v1/devices/{devEui}/readings', { devEui }, { ...opts, query: { ...query } });
  }

  /** Downlinks queued and not yet delivered. LoRaWAN only. */
  async downlinks(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<QueuedDownlink[]> {
    const page = await this.core.call('get', '/api/v1/devices/{devEui}/downlinks', { devEui }, opts);
    return page.result;
  }

  /** A class A device receives it after its next uplink. */
  sendDownlink(devEui: string, input: DownlinkInput, opts: { signal?: AbortSignal } = {}): Promise<{ id: string | null }> {
    const body: Record<string, unknown> = { fPort: input.fPort, confirmed: input.confirmed ?? false };
    if (input.data !== undefined) body.data = base64(input.data);
    if (input.object !== undefined) body.object = input.object;
    return this.core.call('post', '/api/v1/devices/{devEui}/downlinks', { devEui }, { ...opts, body });
  }

  /** Drops the whole queue; the LNS has no remove-one. */
  flushDownlinks(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<{ flushed: boolean }> {
    return this.core.call('delete', '/api/v1/devices/{devEui}/downlinks', { devEui }, opts);
  }

  /** What the device can be told, and what it has been told. */
  commands(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<DeviceCommands> {
    return this.core.call('get', '/api/v1/devices/{devEui}/commands', { devEui }, opts);
  }

  sendCommand(
    devEui: string,
    commandId: string,
    input: { params?: Record<string, number>; confirmed?: boolean; actor?: string } = {},
    opts: { signal?: AbortSignal } = {},
  ): Promise<SentCommand> {
    return this.core.call('post', '/api/v1/devices/{devEui}/commands/{commandId}', { devEui, commandId }, {
      ...opts,
      body: {
        params: input.params ?? {},
        ...(input.confirmed === undefined ? {} : { confirmed: input.confirmed }),
        ...(input.actor === undefined ? {} : { actor: input.actor }),
      },
    });
  }

  /** Register a device, keys and all. A repeat for a device this org already
   *  has updates it (`created: false`). Org admin. */
  provision(input: ProvisionInput, opts: { signal?: AbortSignal } = {}): Promise<ProvisionResult> {
    return this.core.call('post', '/api/v1/provisioning/devices', undefined, { ...opts, body: input });
  }

  /** Claim a device with the code on its label. Registered with keys nobody
   *  is shown. Wrong codes are counted; past the limit this is a 429. */
  claim(input: ClaimInput, opts: { signal?: AbortSignal } = {}): Promise<ClaimResult> {
    return this.core.call('post', '/api/v1/devices/claim', undefined, { ...opts, body: input });
  }

  /** Remove a device from the org and list it in the registry with a new
   *  claim code, returned here only. `confirm` repeats the EUI. The AppKey is
   *  unchanged unless `appKey` gives the one the vendor's tool set. Org admin. */
  release(
    devEui: string,
    input: { confirm: string; appKey?: string; validDays?: number },
    opts: { signal?: AbortSignal } = {},
  ): Promise<RegistryLabel> {
    return this.core.call('post', '/api/v1/devices/{devEui}/release', { devEui }, { ...opts, body: input });
  }

  /** Devices the org is owner of record for. Org admin. */
  get registry(): DeviceRegistry {
    return new DeviceRegistry(this.core);
  }

  /** Offers of devices to and from other organizations. */
  get transfers(): DeviceTransfers {
    return new DeviceTransfers(this.core);
  }

  /** Remove a device. Succeeds with `removed: false` when it is already gone.
   *  Stored uplinks remain. Org admin. */
  async decommission(devEui: string, opts: { signal?: AbortSignal } = {}): Promise<{ devEui: string; removed: boolean }> {
    const answer = await this.core.call('delete', '/api/v1/provisioning/devices/{devEui}', { devEui }, opts);
    return answer.result;
  }
}

export class DeviceRegistry {
  constructor(private readonly core: Core) {}

  async list(query: { status?: RegistryEntry['status'] } = {}, opts: { signal?: AbortSignal } = {}): Promise<Answer<'/api/v1/device-registry', 'get'>['result']> {
    const page = await this.core.call('get', '/api/v1/device-registry', undefined, { ...opts, query: { ...query } });
    return page.result;
  }

  /** All or nothing. Each code and its label is in this answer only. */
  async import(
    input: { devices?: RegistryRow[]; csv?: string; deviceType?: string; profileId?: string; validDays?: number },
    opts: { signal?: AbortSignal } = {},
  ): Promise<Answer<'/api/v1/device-registry', 'post'>['result']> {
    const page = await this.core.call('post', '/api/v1/device-registry', undefined, { ...opts, body: input });
    return page.result;
  }

  /** A new code for an unclaimed entry; the old one stops claiming. */
  newCode(entryId: string, opts: { signal?: AbortSignal } = {}): Promise<RegistryLabel> {
    return this.core.call('post', '/api/v1/device-registry/{entryId}/code', { entryId }, opts);
  }

  withdraw(entryId: string, input: { confirm: string }, opts: { signal?: AbortSignal } = {}): Promise<Answer<'/api/v1/device-registry/{entryId}', 'delete'>> {
    return this.core.call('delete', '/api/v1/device-registry/{entryId}', { entryId }, { ...opts, body: input });
  }
}

export class DeviceTransfers {
  constructor(private readonly core: Core) {}

  async list(
    query: { direction?: 'incoming' | 'outgoing'; status?: TransferStatus | 'open' } = {},
    opts: { signal?: AbortSignal } = {},
  ): Promise<Answer<'/api/v1/device-transfers', 'get'>['result']> {
    const page = await this.core.call('get', '/api/v1/device-transfers', undefined, { ...opts, query: { ...query } });
    return page.result;
  }

  get(transferId: string, opts: { signal?: AbortSignal } = {}): Promise<DeviceTransfer> {
    return this.core.call('get', '/api/v1/device-transfers/{transferId}', { transferId }, opts);
  }

  /** Nothing moves until an admin of the other org accepts. */
  offer(input: TransferOffer, opts: { signal?: AbortSignal } = {}): Promise<DeviceTransfer> {
    return this.core.call('post', '/api/v1/device-transfers', undefined, { ...opts, body: input });
  }

  /** The devices move in with their keys and session. A 502 means the LNS
   *  refused part way and every device moved was put back. */
  accept(
    transferId: string,
    input: { confirm: string; application?: string; profiles?: Record<string, string> },
    opts: { signal?: AbortSignal } = {},
  ): Promise<DeviceTransfer> {
    return this.core.call('post', '/api/v1/device-transfers/{transferId}/accept', { transferId }, { ...opts, body: input });
  }

  decline(transferId: string, opts: { signal?: AbortSignal } = {}): Promise<DeviceTransfer> {
    return this.core.call('post', '/api/v1/device-transfers/{transferId}/decline', { transferId }, opts);
  }

  cancel(transferId: string, opts: { signal?: AbortSignal } = {}): Promise<DeviceTransfer> {
    return this.core.call('post', '/api/v1/device-transfers/{transferId}/cancel', { transferId }, opts);
  }
}
