import type { Answer } from '../core.js';
import type { Core } from '../core.js';
import type { FirmwareDeviceStage } from '../events.js';

type Opts = { signal?: AbortSignal };

export type MulticastGroup = Answer<'/api/v1/multicast-groups/{groupId}', 'get'>;

export interface MulticastGroupInput {
  name: string;
  applicationId: string;
  region: string;
  groupType?: 'B' | 'C';
  /** Defaults to the region's RX2 data rate. */
  dr?: number;
  /** Hz. Defaults to the region's RX2 frequency. */
  frequency?: number;
  pingSlotPeriodicity?: number;
  schedulingType?: 'delay' | 'gps_time';
}

export type Relay = Answer<'/api/v1/relays', 'get'>['result'][number];

export type FirmwareImage = Answer<'/api/v1/firmware/images/{imageId}', 'patch'>;

export type FirmwareDeploymentStatus = 'draft' | 'running' | 'finished' | 'failed' | 'canceled';

export type FirmwareEstimate = NonNullable<FirmwarePlan['estimate']>;

/** Which devices, and how the session runs. Every selector given must hold. */
export interface FirmwareDeploymentInput {
  imageId: string;
  devEuis?: string[];
  deviceTypeId?: string;
  applicationId?: string;
  tags?: Record<string, string>;
  groupType?: 'B' | 'C';
  dr?: number;
  frequency?: number;
  pingSlotPeriodicity?: number;
  schedulingType?: 'delay' | 'gps_time';
  redundancyPercent?: number;
  fragmentSize?: number;
  unicastMaxRetries?: number;
  requestStatus?: 'none' | 'after_enqueue' | 'after_session_timeout';
  descriptor?: string;
  completeTags?: Record<string, string>;
  gatewayIds?: string[];
}

export type FirmwarePlan = Answer<'/api/v1/firmware/plan', 'post'>;

export type FirmwareDeployment = Answer<'/api/v1/firmware/deployments', 'post'>;

export class MulticastGroups {
  constructor(private readonly core: Core) {}

  async list(opts: Opts = {}): Promise<Answer<'/api/v1/multicast-groups', 'get'>['result']> {
    return (await this.core.call('get', '/api/v1/multicast-groups', undefined, opts)).result;
  }

  /** The only answer that carries the session keys; they go on the devices out of band. */
  create(input: MulticastGroupInput, opts: Opts = {}): Promise<Answer<'/api/v1/multicast-groups', 'post'>> {
    return this.core.call('post', '/api/v1/multicast-groups', undefined, { ...opts, body: input });
  }

  get(id: string, opts: Opts = {}): Promise<MulticastGroup> {
    return this.core.call('get', '/api/v1/multicast-groups/{groupId}', { groupId: id }, opts);
  }

  async delete(id: string, opts: Opts = {}): Promise<void> {
    await this.core.call('delete', '/api/v1/multicast-groups/{groupId}', { groupId: id }, opts);
  }

  addDevice(id: string, devEui: string, opts: Opts = {}): Promise<{ added: string }> {
    return this.core.call('post', '/api/v1/multicast-groups/{groupId}/devices', { groupId: id }, { ...opts, body: { devEui } });
  }

  removeDevice(id: string, devEui: string, opts: Opts = {}): Promise<{ removed: string }> {
    return this.core.call('delete', '/api/v1/multicast-groups/{groupId}/devices/{devEui}', { groupId: id, devEui }, opts);
  }

  addGateway(id: string, gatewayId: string, opts: Opts = {}): Promise<{ added: string }> {
    return this.core.call('post', '/api/v1/multicast-groups/{groupId}/gateways', { groupId: id }, { ...opts, body: { gatewayId } });
  }

  removeGateway(id: string, gatewayId: string, opts: Opts = {}): Promise<{ removed: string }> {
    return this.core.call('delete', '/api/v1/multicast-groups/{groupId}/gateways/{gatewayId}', { groupId: id, gatewayId }, opts);
  }

  /** One downlink for every member; `data` is base64. */
  send(id: string, fPort: number, data: string, opts: Opts = {}): Promise<Answer<'/api/v1/multicast-groups/{groupId}/queue', 'post'>> {
    return this.core.call('post', '/api/v1/multicast-groups/{groupId}/queue', { groupId: id }, { ...opts, body: { fPort, data } });
  }

  async flush(id: string, opts: Opts = {}): Promise<void> {
    await this.core.call('delete', '/api/v1/multicast-groups/{groupId}/queue', { groupId: id }, opts);
  }
}

export class Relays {
  constructor(private readonly core: Core) {}

  async list(opts: Opts = {}): Promise<Relay[]> {
    return (await this.core.call('get', '/api/v1/relays', undefined, opts)).result;
  }

  async devices(relayDevEui: string, opts: Opts = {}): Promise<Answer<'/api/v1/relays/{relayEui}/devices', 'get'>['result']> {
    return (await this.core.call('get', '/api/v1/relays/{relayEui}/devices', { relayEui: relayDevEui }, opts)).result;
  }

  addDevice(relayDevEui: string, devEui: string, opts: Opts = {}): Promise<Answer<'/api/v1/relays/{relayEui}/devices', 'post'>> {
    return this.core.call('post', '/api/v1/relays/{relayEui}/devices', { relayEui: relayDevEui }, { ...opts, body: { devEui } });
  }

  removeDevice(relayDevEui: string, devEui: string, opts: Opts = {}): Promise<{ removed: string }> {
    return this.core.call('delete', '/api/v1/relays/{relayEui}/devices/{devEui}', { relayEui: relayDevEui, devEui }, opts);
  }
}

/** Images are uploaded as multipart from the console or the Python SDK. */
export class Firmware {
  constructor(private readonly core: Core) {}

  async images(opts: Opts = {}): Promise<FirmwareImage[]> {
    return (await this.core.call('get', '/api/v1/firmware/images', undefined, opts)).result;
  }

  /** Org admin. On an image with no type, or one no deployment used. */
  setImageType(id: string, deviceTypeId: string, opts: Opts = {}): Promise<FirmwareImage> {
    return this.core.call('patch', '/api/v1/firmware/images/{imageId}', { imageId: id }, { ...opts, body: { deviceTypeId } });
  }

  /** What a deployment would do and how long it would take; changes nothing. */
  plan(input: FirmwareDeploymentInput, opts: Opts = {}): Promise<FirmwarePlan> {
    return this.core.call('post', '/api/v1/firmware/plan', undefined, { ...opts, body: input });
  }

  /** Org admin. A draft: nothing reaches the LNS until `start`. */
  create(name: string, input: FirmwareDeploymentInput, opts: Opts = {}): Promise<FirmwareDeployment> {
    return this.core.call('post', '/api/v1/firmware/deployments', undefined, { ...opts, body: { name, ...input } });
  }

  async list(opts: Opts = {}): Promise<FirmwareDeployment[]> {
    return (await this.core.call('get', '/api/v1/firmware/deployments', undefined, opts)).result;
  }

  get(id: string, opts: Opts = {}): Promise<FirmwareDeployment> {
    return this.core.call('get', '/api/v1/firmware/deployments/{deploymentId}', { deploymentId: id }, opts);
  }

  /** Org admin. Reflashes devices: `confirm` is the deployment's name, exactly. */
  start(id: string, confirm: string, opts: Opts = {}): Promise<FirmwareDeployment> {
    return this.core.call('post', '/api/v1/firmware/deployments/{deploymentId}/start', { deploymentId: id }, { ...opts, body: { confirm } });
  }

  cancel(id: string, opts: Opts = {}): Promise<FirmwareDeployment> {
    return this.core.call('post', '/api/v1/firmware/deployments/{deploymentId}/cancel', { deploymentId: id }, opts);
  }
}
