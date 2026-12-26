/**
 * Gateways: the org's own, what they hear, and operating them -- net-api's
 * routes/gateways.py and plugins/gateway_ops.
 *
 * What a call may do is the caller's rights on that gateway: a gateways:read
 * key reads the org's gateways; restarting, updating, offering or removing one
 * needs gateways:write and org:admin. Shells and a gateway's web interface are
 * not in the API; a person opens them in the console.
 */

import type { Answer } from '../core.js';
import type { Core } from '../core.js';

type Opts = { signal?: AbortSignal };

/**
 * What the caller may do to one gateway. Empty for a gateway no org owns.
 * Network staff get `read`, and `transfer` (an offer) on an unowned one.
 */
export type GatewayAction = 'read' | 'manage' | 'console' | 'shell' | 'transfer' | 'release';

export type Gateway = NonNullable<Answer<'/api/v1/gateways', 'get'>['result']>[number];

export type GatewayDevices = Answer<'/api/v1/gateways/{gatewayId}/devices', 'get'>;

export type GatewayNetworkPlane = NonNullable<GatewayNetwork['wireguard']>;

export type GatewayNetwork = Answer<'/api/v1/gateways/{gatewayId}/network', 'get'>;

export type GatewayBackhaul = Answer<'/api/v1/gateway-ops/{gatewayId}/backhaul', 'get'>;

export type GatewayTransfer = Answer<'/api/v1/gateway-ops/gateways/{gatewayId}/transfer', 'post'>;

export class Gateways {
  constructor(private readonly core: Core) {}

  /** The org's gateways, and community ones on its map. */
  async list(opts: Opts = {}): Promise<Gateway[]> {
    const page = await this.core.call('get', '/api/v1/gateways', undefined, opts);
    return page.result;
  }

  metrics(gatewayId: string, query: { hours?: number; aggregation?: 'HOUR' | 'DAY' | 'MONTH' } = {}, opts: Opts = {}): Promise<Record<string, unknown>> {
    return this.core.call('get', '/api/v1/gateways/{gatewayId}/metrics', { gatewayId }, { ...opts, query: { ...query } });
  }

  /** Devices it heard, and devices in its tenant never heard by anything. */
  devices(gatewayId: string, query: { days?: number } = {}, opts: Opts = {}): Promise<GatewayDevices> {
    return this.core.call('get', '/api/v1/gateways/{gatewayId}/devices', { gatewayId }, { ...opts, query: { ...query } });
  }

  /** Asks the gateway itself, over its management link. */
  status(gatewayId: string, opts: Opts = {}): Promise<Record<string, unknown>> {
    return this.core.call('get', '/api/v1/gateway-ops/{gatewayId}/status', { gatewayId }, opts);
  }

  /** Which network its tunnel and SIM are on: the org's own or Pulzr's. Never touches the gateway. */
  network(gatewayId: string, opts: Opts = {}): Promise<GatewayNetwork> {
    return this.core.call('get', '/api/v1/gateways/{gatewayId}/network', { gatewayId }, opts);
  }

  /** Never touches the gateway. */
  backhaul(gatewayId: string, opts: Opts = {}): Promise<GatewayBackhaul> {
    return this.core.call('get', '/api/v1/gateway-ops/{gatewayId}/backhaul', { gatewayId }, opts);
  }

  restart(gatewayId: string, opts: Opts = {}): Promise<Answer<'/api/v1/gateway-ops/{gatewayId}/restart', 'post'>> {
    return this.core.call('post', '/api/v1/gateway-ops/{gatewayId}/restart', { gatewayId }, opts);
  }

  /** Offer it to another org by alias; `confirm` repeats the EUI. */
  offer(gatewayId: string, body: { toOrg: string; confirm: string; note?: string }, opts: Opts = {}): Promise<GatewayTransfer> {
    return this.core.call('post', '/api/v1/gateway-ops/gateways/{gatewayId}/transfer', { gatewayId }, { ...opts, body });
  }

  async transfers(opts: Opts = {}): Promise<GatewayTransfer[]> {
    const page = await this.core.call('get', '/api/v1/gateway-ops/transfers', undefined, opts);
    return page.result;
  }

  accept(transferId: string, confirm: string, opts: Opts = {}): Promise<Record<string, unknown>> {
    return this.core.call('post', '/api/v1/gateway-ops/transfers/{transferId}/accept', { transferId }, { ...opts, body: { confirm } });
  }

  decline(transferId: string, opts: Opts = {}): Promise<GatewayTransfer> {
    return this.core.call('post', '/api/v1/gateway-ops/transfers/{transferId}/decline', { transferId }, opts);
  }

  cancel(transferId: string, opts: Opts = {}): Promise<GatewayTransfer> {
    return this.core.call('post', '/api/v1/gateway-ops/transfers/{transferId}/cancel', { transferId }, opts);
  }
}
