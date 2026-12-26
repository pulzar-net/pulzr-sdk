/**
 * SIMs: the ones in the org's gateways, and on its own cellular network --
 * net-api's routes/sims.py.
 *
 * What a call may do is the caller's rights on that SIM, which each entry
 * carries as `can`: a gateways:read key reads the org's SIMs; changing or
 * resetting one needs gateways:write and org:admin. Other orgs' SIMs answer
 * 404. A SIM's device web UI is not in the API; a person opens it in the
 * console.
 */

import type { Answer } from '../core.js';
import type { Core } from '../core.js';

type Opts = { signal?: AbortSignal };
type OnNetwork = { network?: string };
/** `org`: one org's SIMs, of the caller's org and the sub-orgs it manages. */
type Listed = OnNetwork & { org?: string };

export type SimAction = 'read' | 'manage' | 'console';

export type Sim = NonNullable<SimList['result']>[number];

export type SimList = Answer<'/api/v1/sims', 'get'>;

export interface SimUsageDay {
  day: string;
  remainingMb: number;
  usedMb: number | null;
  toppedUpMb: number | null;
  sims: number;
  notEnabled: number;
}

export class Sims {
  constructor(private readonly core: Core) {}

  list(query: Listed = {}, opts: Opts = {}): Promise<SimList> {
    return this.core.call('get', '/api/v1/sims', undefined, { ...opts, query: { ...query } });
  }

  /** Whether each SIM is attached right now, by ICCID. Null is unknown, not off. */
  status(query: Listed = {}, opts: Opts = {}): Promise<Answer<'/api/v1/sims/status', 'get'>> {
    return this.core.call('get', '/api/v1/sims/status', undefined, { ...opts, query: { ...query } });
  }

  usage(query: Listed & { days?: number } = {}, opts: Opts = {}): Promise<Answer<'/api/v1/sims/usage', 'get'>> {
    return this.core.call('get', '/api/v1/sims/usage', undefined, { ...opts, query: { ...query } });
  }

  get(iccid: string, query: OnNetwork = {}, opts: Opts = {}): Promise<Answer<'/api/v1/sims/{iccid}/detail', 'get'>> {
    return this.core.call('get', '/api/v1/sims/{iccid}/detail', { iccid }, { ...opts, query: { ...query } });
  }

  billing(iccid: string, query: OnNetwork = {}, opts: Opts = {}): Promise<Record<string, unknown>> {
    return this.core.call('get', '/api/v1/sims/{iccid}/billing', { iccid }, { ...opts, query: { ...query } });
  }

  /** Enable or disable it (disabling takes its gateway off cellular), lock it to its modem, or rename it. */
  update(iccid: string, body: { enabled?: boolean; imeiLock?: boolean; label?: string }, query: OnNetwork = {}, opts: Opts = {}): Promise<Record<string, unknown>> {
    return this.core.call('patch', '/api/v1/sims/{iccid}', { iccid }, { ...opts, query: { ...query }, body });
  }

  /** Force a re-attach. Its gateway is off cellular for up to a minute. */
  reset(iccid: string, query: OnNetwork = {}, opts: Opts = {}): Promise<Record<string, unknown>> {
    return this.core.call('post', '/api/v1/sims/{iccid}/reset', { iccid }, { ...opts, query: { ...query } });
  }
}
