/**
 * LoRa Basics Station gateways: registering one, and its CUPS and LNS
 * credentials -- net-api's routes/basic_station.py.
 *
 * `register` and `setup` return the credential files once; nothing can show
 * them again. Both, and `rotate` and `revoke`, need gateways:write and
 * org:admin; `status` needs gateways:read.
 */

import type { Answer } from '../core.js';
import type { Core } from '../core.js';

type Opts = { signal?: AbortSignal };
export type BasicStationAuth = 'token' | 'certificate';

export type BasicStationBundle = Answer<'/api/v1/gateways/{gatewayId}/basic-station/setup', 'post'>;

export interface BasicStationCredential {
  version: number;
  kind: BasicStationAuth;
  issuedAt: string;
  issuedVia: 'bundle' | 'cups';
  notAfter: string | null;
  id: string;
  pending: Omit<BasicStationCredential, 'pending'> | null;
}

export type BasicStationStatus = Answer<'/api/v1/gateways/{gatewayId}/basic-station', 'get'>;

export class BasicStation {
  constructor(private readonly core: Core) {}

  /** Add a Basics Station gateway to the org and issue its bundle. */
  register(gatewayId: string, name: string, options: Opts & { auth?: BasicStationAuth } = {}): Promise<Answer<'/api/v1/gateways/basic-station', 'post'>> {
    const { auth = 'token', ...opts } = options;
    return this.core.call('post', '/api/v1/gateways/basic-station', undefined, { ...opts, body: { gatewayId, name, auth } });
  }

  /** LNS connection, last CUPS check-in, and each credential's version. */
  status(gatewayId: string, opts: Opts = {}): Promise<BasicStationStatus> {
    return this.core.call('get', '/api/v1/gateways/{gatewayId}/basic-station', { gatewayId }, opts);
  }

  /** A new bundle for a gateway holding no working credentials. */
  setup(gatewayId: string, options: Opts & { auth?: BasicStationAuth } = {}): Promise<BasicStationBundle> {
    const { auth, ...opts } = options;
    return this.core.call('post', '/api/v1/gateways/{gatewayId}/basic-station/setup', { gatewayId }, {
      ...opts,
      body: auth ? { auth } : {},
    });
  }

  /** New credentials over CUPS at the next check-in; the old work until the gateway uses the new. */
  rotate(gatewayId: string, opts: Opts = {}): Promise<BasicStationStatus> {
    return this.core.call('post', '/api/v1/gateways/{gatewayId}/basic-station/rotate', { gatewayId }, opts);
  }

  /** Refuse every credential the gateway holds. `confirm` is its EUI. */
  revoke(gatewayId: string, confirm: string, opts: Opts = {}): Promise<BasicStationStatus> {
    return this.core.call('post', '/api/v1/gateways/{gatewayId}/basic-station/revoke', { gatewayId }, {
      ...opts,
      body: { confirm },
    });
  }
}
