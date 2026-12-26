/**
 * Airtime and fair use, solved locations, and coverage: net-api's
 * routes/airtime.py, routes/location.py and routes/coverage.py.
 */

import type { Answer } from '../core.js';
import type { Core } from '../core.js';
import type { FairUsePolicy } from '../events.js';

type Opts = { signal?: AbortSignal };

export type AirtimeDay = NonNullable<DeviceAirtime['today']>;

export type DeviceAirtime = Answer<'/api/v1/devices/{devEui}/airtime', 'get'>;

export type OrgAirtime = Answer<'/api/v1/airtime', 'get'>;

export type SolvedPosition = NonNullable<DeviceLocation['solved']>;

export type ReportedPosition = NonNullable<DeviceLocation['reported']>;

export type DeviceLocation = Answer<'/api/v1/devices/{devEui}/location', 'get'>;

export type CoverageCellProperties = NonNullable<NonNullable<CoverageCollection['features']>[number]['properties']>;

export type CoverageCollection = Answer<'/api/v1/public/coverage', 'get'>;

export type CoverageSignal = NonNullable<CoverageAt['best']>;

export type CoverageAt = Answer<'/api/v1/coverage/at', 'get'>;

export interface MapperFix {
  /** ISO-8601, or epoch milliseconds as `GeolocationPosition.timestamp` gives it. */
  time: string | number;
  latitude: number;
  longitude: number;
  accuracy?: number | null;
}

export type MapperSession = Answer<'/api/v1/coverage/sessions', 'post'>;

type Bbox = readonly [west: number, south: number, east: number, north: number];

export class Airtime {
  constructor(private readonly core: Core) {}

  /** One device's time on air by UTC day, today live, against its plan's policy. */
  device(devEui: string, query: { days?: number } = {}, opts: Opts = {}): Promise<DeviceAirtime> {
    return this.core.call('get', '/api/v1/devices/{devEui}/airtime', { devEui }, { ...opts, query: { ...query } });
  }

  /** The org's devices on one day, heaviest share of their allowance first. */
  day(query: { day?: string; limit?: number } = {}, opts: Opts = {}): Promise<OrgAirtime> {
    return this.core.call('get', '/api/v1/airtime', undefined, { ...opts, query: { ...query } });
  }
}

export class Coverage {
  constructor(private readonly core: Core) {}

  /** The org's cells: best gateway per cell, or one gateway's with `gatewayId`. */
  cells(query: { gatewayId?: string; resolution?: 6 | 7 | 8 | 9; bbox?: Bbox } = {}, opts: Opts = {}): Promise<CoverageCollection> {
    const { bbox, ...rest } = query;
    return this.core.call('get', '/api/v1/coverage', undefined, {
      ...opts, query: { ...rest, bbox: bbox ? bbox.join(',') : undefined },
    });
  }

  at(latitude: number, longitude: number, opts: Opts = {}): Promise<CoverageAt> {
    return this.core.call('get', '/api/v1/coverage/at', undefined, { ...opts, query: { latitude, longitude } });
  }

  /** The public layer: Pulzr-operated gateways only, from orgs that share. No key needed. */
  public(bbox: Bbox, query: { resolution?: 6 | 7 | 8 } = {}, opts: Opts = {}): Promise<CoverageCollection> {
    return this.core.call('get', '/api/v1/public/coverage', undefined, {
      ...opts, query: { ...query, bbox: bbox.join(',') },
    });
  }

  settings(opts: Opts = {}): Promise<Answer<'/api/v1/coverage/settings', 'get'>> {
    return this.core.call('get', '/api/v1/coverage/settings', undefined, opts);
  }

  /** Org admin. */
  setPublic(value: boolean, opts: Opts = {}): Promise<Answer<'/api/v1/coverage/settings', 'put'>> {
    return this.core.call('put', '/api/v1/coverage/settings', undefined, { ...opts, body: { public: value } });
  }

  startSession(devEui: string, opts: Opts = {}): Promise<MapperSession> {
    return this.core.call('post', '/api/v1/coverage/sessions', undefined, { ...opts, body: { devEui } });
  }

  /** At most 120 per call; matched to uplinks heard within 15 seconds. */
  addFixes(sessionId: string, fixes: MapperFix[], opts: Opts = {}): Promise<MapperSession> {
    return this.core.call('post', '/api/v1/coverage/sessions/{sessionId}/fixes', { sessionId }, { ...opts, body: { fixes } });
  }

  stopSession(sessionId: string, opts: Opts = {}): Promise<MapperSession> {
    return this.core.call('post', '/api/v1/coverage/sessions/{sessionId}/stop', { sessionId }, opts);
  }
}
