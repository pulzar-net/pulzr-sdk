/**
 * Response and request shapes, from the routes in net-api/routes/. Objects the
 * API passes through from elsewhere -- a codec's decoded fields, a model's
 * tool input, the LNS's own records -- are left as `Record<string, unknown>`
 * rather than guessed at.
 */

import type { Answer } from './core.js';

import type {
  AnyEvent,
  CanonicalReading,
  EventType,
  FindingSeverity,
  FindingStatus,
  ToolClass,
} from './events.js';

export type Json = Record<string, unknown>;

// ── devices ─────────────────────────────────────────────────────────────────

export type DeviceHealth = NonNullable<DeviceHealthList['result']>[number];

/** Devices that have reported. One never heard from is absent, not offline. */
export type DeviceHealthList = Answer<'/api/v1/data/devices/health', 'get'>;

export type DeviceTypeRef = NonNullable<DeviceDetail['deviceType']>;

export type DeviceDetail = Answer<'/api/v1/data/devices/{devEui}', 'get'>;

export type QueuedDownlink = NonNullable<Answer<'/api/v1/devices/{devEui}/downlinks', 'get'>['result']>[number];

export interface DownlinkInput {
  fPort: number;
  /** Raw bytes, or base64 of them. Give this or `object`, not both. */
  data?: Uint8Array | string;
  /** Encoded by the device profile's codec. */
  object?: Json;
  confirmed?: boolean;
}

export type SentCommand = Answer<'/api/v1/devices/{devEui}/commands/{commandId}', 'post'>;

export type DeviceCommands = Answer<'/api/v1/devices/{devEui}/commands', 'get'>;

export type ProvisionInput =
  | {
      transport?: 'lorawan';
      devEui: string;
      joinEui?: string;
      appKey: string;
      deviceProfile: string;
      application?: string;
      name?: string;
      tags?: Record<string, string>;
    }
  | {
      transport: 'ble';
      mac: string;
      /** A Bluetooth device type, by id or "Vendor Model". */
      deviceType: string;
      application?: string;
      name?: string;
      description?: string;
      tags?: Record<string, string>;
      password?: string;
      minRssi?: number;
    };

export type ProvisionResult = Answer<'/api/v1/provisioning/devices', 'post'>;

// ── readings ────────────────────────────────────────────────────────────────

export type Window = 'now-1h' | 'now-6h' | 'now-24h' | 'now-7d' | 'now-30d' | 'now-90d';
export type Aggregate = 'mean' | 'min' | 'max' | 'last' | 'count' | 'sum';

export type Quantity = NonNullable<Answer<'/api/v1/quantities', 'get'>['result']>[number];

export type LatestReadings = NonNullable<Answer<'/api/v1/readings/latest', 'get'>['result']>[number];

export interface LatestQuery {
  quantity?: string;
  channel?: string;
  applicationId?: string;
  devices?: string[];
  deviceTypeId?: string;
}

export interface SeriesQuery {
  quantity: string;
  channel?: string;
  from?: Window;
  /** `<n><s|m|h|d>`, e.g. `15m`; chosen from the window when omitted. */
  interval?: string;
  aggregate?: Aggregate;
  devices?: string[];
  applicationId?: string;
  groupBy?: 'device' | 'none';
}

export type Series = Answer<'/api/v1/readings', 'get'>;

export type DeviceReadings = Answer<'/api/v1/devices/{devEui}/readings', 'get'>;

// ── device types ────────────────────────────────────────────────────────────

export interface FieldSchemaEntry {
  type?: string;
  unit?: string;
  description?: string;
  quantity?: string;
  channel?: string;
  [key: string]: unknown;
}

export type DeviceType = NonNullable<Answer<'/api/v1/device-types', 'get'>['result']>[number];

export type CodecVersion = NonNullable<Answer<'/api/v1/device-types/{deviceTypeId}/versions', 'get'>['result']>[number];

export type DeployResult = Answer<'/api/v1/device-types/{deviceTypeId}/deploy', 'post'>;

/** `null` removes a field's mapping. */
export type QuantityMapping = Record<string, { quantity: string; unit?: string; channel?: string } | null>;

// ── events and webhooks ─────────────────────────────────────────────────────

export interface EventPage {
  result: AnyEvent[];
  /** Forward pages always carry the cursor to send next, even when empty. */
  next: string | null;
  hasMore: boolean;
}

export interface EventQuery {
  /** Oldest first, after this cursor. */
  after?: string;
  /** Newest first, before this cursor; `now` is the newest page. */
  before?: string;
  types?: EventType[];
  subject?: string;
  /** 1 to 500. */
  limit?: number;
}

export interface EventTypeInfo {
  type: EventType;
  description: string;
}

export type DeliveryStatus = 'pending' | 'failed' | 'succeeded' | 'abandoned';

export type Webhook = NonNullable<Answer<'/api/v1/webhooks', 'get'>['result']>[number];

export interface WebhookInput {
  url: string;
  eventTypes: EventType[];
  applicationIds?: string[];
  description?: string | null;
}

export interface WebhookUpdate {
  url?: string;
  eventTypes?: EventType[];
  applicationIds?: string[];
  description?: string | null;
  enabled?: boolean;
}

export type WebhookDelivery = Answer<'/api/v1/webhooks/{webhookId}/deliveries', 'get'>['result'][number];

// ── integrations ────────────────────────────────────────────────────────────

export type IntegrationTemplateId =
  | 'influxdb'
  | 'datacake'
  | 'thingsboard'
  | 'aws_iot_core'
  | 'azure_iot_hub'
  | 'akenza'
  | 'ubidots'
  | 'tagoio'
  | 's3';

export type IntegrationTemplate = NonNullable<Answer<'/api/v1/integrations/templates', 'get'>['result']>[number];

export type Integration = NonNullable<Answer<'/api/v1/integrations', 'get'>['result']>[number];

export interface IntegrationInput {
  template: IntegrationTemplateId;
  name: string;
  settings: Record<string, unknown>;
  eventTypes?: EventType[];
  applicationIds?: string[];
}

export interface IntegrationUpdate {
  name?: string;
  settings?: Record<string, unknown>;
  eventTypes?: EventType[];
  applicationIds?: string[];
  enabled?: boolean;
}

/** A request as rendered for a person, credentials masked as `****`. */
export interface IntegrationRequest {
  method: string;
  url: string;
  headers: Record<string, string>;
  body: string;
  bodyBytes: number;
}

export type IntegrationDelivery = NonNullable<Answer<'/api/v1/integrations/{integrationId}/deliveries', 'get'>['result']>[number];

// ── onboarding ──────────────────────────────────────────────────────────────

export type OnboardingStatus =
  | 'identifying'
  | 'generating'
  | 'verifying'
  | 'ready'
  | 'deploying'
  | 'registering'
  | 'waiting_for_uplink'
  | 'live'
  | 'failed'
  | 'abandoned';

export interface CatalogHit {
  source: 'org' | 'parkeze' | 'repository';
  /** A device type id, or `vendor/device` for the repository. */
  id: string;
  vendor: string;
  model: string;
  transport: 'lorawan' | 'ble';
  description: string;
  /** A device registered now would decode. */
  ready: boolean;
  deviceProfileId: string | null;
  hasCodec: boolean | null;
}

export type LorawanSettings = NonNullable<OnboardingSession['lorawan']>;

export type OnboardingSession = NonNullable<Answer<'/api/v1/onboarding/sessions', 'get'>['result']>[number];

/** Bytes, or base64 of them. */
export type Upload = Uint8Array | string;

export interface OnboardingStart {
  catalog?: { source: CatalogHit['source']; id: string };
  datasheetText?: string;
  datasheetPdf?: Upload;
  datasheetPdfFilename?: string;
  /** PNG or JPEG. */
  labelPhoto?: Upload;
  vendor?: string;
  model?: string;
  /** The payload format the board speaks. Needs `vendor` and `model`. */
  decoder?: 'cayenne_lpp';
}

export interface OnboardingAccept {
  lorawan?: Partial<LorawanSettings>;
  fieldSchema?: Record<string, { quantity?: string | null; channel?: string | null }>;
}

export interface OnboardingDevicesInput {
  devices?: Array<
    | { devEui: string; joinEui?: string; appKey: string; name?: string }
    | { qr: string; appKey: string; name?: string }
    | { mac: string; name?: string }
  >;
  /** LoRa Alliance TR005 texts, `LW:D0:...`. */
  qr?: string[];
  csv?: string;
  labelPhoto?: Upload;
  application?: string;
}

export interface ParsedDeviceRow {
  name: string | null;
  devEui?: string;
  joinEui?: string;
  appKey?: string;
  mac?: string | null;
  qr?: string;
  problem: string | null;
}

export interface DryRunResult {
  rows: ParsedDeviceRow[];
  problems: Array<{ row: number; devEui: string | null; error: string }>;
}

export interface RegisterResult {
  result: Array<{ devEui: string | null; ok: boolean; created?: boolean; error?: string }>;
  session: OnboardingSession;
}

export interface OnboardingMetricsBucket {
  started: number;
  live: number;
  medianSeconds: number | null;
  p90Seconds: number | null;
}

export type OnboardingMetrics = Answer<'/api/v1/onboarding/metrics', 'get'>;

export type OnboardingWatchEvent =
  | { type: 'session'; data: OnboardingSession }
  | { type: 'join'; data: { devEui: string; time: string } }
  | {
      type: 'uplink';
      data: {
        devEui: string;
        time: string;
        fPort: number | null;
        seq: number | null;
        rssi: number | null;
        snr: number | null;
        data: Json;
        readings: CanonicalReading[];
      };
    }
  | { type: 'first_uplink'; data: { devEui: string | null; time: string; secondsToFirstUplink: number | null } }
  | { type: 'end'; data: { reason: 'failed' | 'abandoned' | 'live' | 'deadline' } };

// ── agents ──────────────────────────────────────────────────────────────────

export type RunStatus = 'queued' | 'running' | 'awaiting_approval' | 'completed' | 'failed' | 'cancelled';
export type Effort = 'low' | 'medium' | 'high' | 'xhigh' | 'max';
export type Autonomy = 'observe' | 'propose' | 'act';

export type Usage = NonNullable<Run['usage']>;

export type Run = Answer<'/api/v1/agent/runs/{runId}/cancel', 'post'>;

export type PageContext = NonNullable<Thread['pageContext']>;

export type Thread = NonNullable<Answer<'/api/v1/agent/threads', 'get'>['result']>[number];

/** Anthropic content blocks, stored as the model produced them. */
export type ContentBlock =
  | { type: 'text'; text: string }
  | { type: 'thinking'; thinking: string; signature: string }
  | { type: 'redacted_thinking'; [key: string]: unknown }
  | { type: 'tool_use'; id: string; name: string; input: Json }
  | {
      type: 'tool_result';
      tool_use_id: string;
      content: string | Array<{ type: 'text'; text: string }>;
      is_error?: boolean;
    }
  | { type: 'fallback'; [key: string]: unknown };

export type Message = NonNullable<ThreadDetail['messages']>[number];

export type Approval = NonNullable<RunDetail['approvals']>[number];

export type ThreadDetail = Answer<'/api/v1/agent/threads/{threadId}', 'get'>;

export interface SendInput {
  text: string;
  pageContext?: PageContext;
  /** Writes run without asking; deletions still wait for a person. */
  autoApproveWrites?: boolean;
  effort?: Effort;
}

export interface Decision {
  toolUseId: string;
  approve: boolean;
  /** Required to approve a destructive action: its `confirm` value. */
  confirm?: string;
}

/** What `send` and `approve` stream, narrowed by `type`. */
export type AgentStreamEvent =
  | { type: 'run'; data: { runId: string; threadId: string | null; status: 'running' } }
  /** Markdown. Text after a `tool_result` begins a new assistant turn. */
  | { type: 'text'; data: { delta: string } }
  | { type: 'thinking'; data: { delta: string } }
  /** A tool call has begun; its input follows as `tool_input` while it is written. */
  | { type: 'tool_start'; data: { id: string; name: string } }
  /** The next piece of a call's input, as JSON text: joined, they are the input. */
  | { type: 'tool_input'; data: { id: string; delta: string } }
  | { type: 'tool_call'; data: { id: string; name: string; input: Json; class: ToolClass } }
  | { type: 'tool_result'; data: { id: string; name: string; isError: boolean; summary: string; truncated: boolean } }
  | { type: 'approval_required'; data: { runId: string; approvals: Approval[] } }
  /** Run totals so far. */
  | { type: 'usage'; data: Usage }
  /** Always last. Refetch the thread for the stored transcript. */
  | { type: 'done'; data: { runId: string; status: RunStatus; stopReason: string | null } }
  | { type: 'error'; data: { error: string } };

export type Triggers = NonNullable<Agent['triggers']>;

export type Agent = NonNullable<Answer<'/api/v1/agents', 'get'>['result']>[number];

export interface AgentInput {
  name?: string;
  template?: string;
  instructions?: string;
  triggers?: Partial<Triggers>;
  autonomy?: Autonomy;
  scopes?: string[];
  effort?: Effort;
  enabled?: boolean;
}

export type AgentTemplate = NonNullable<AgentTemplates['result']>[number];

export type AgentTemplates = Answer<'/api/v1/agents/templates', 'get'>;

export type RunDetail = Answer<'/api/v1/agents/runs/{runId}', 'get'>;

export type Finding = NonNullable<Answer<'/api/v1/agents/findings', 'get'>['result']>[number];

export interface FindingQuery {
  status?: FindingStatus;
  severity?: FindingSeverity;
  agent?: string;
}

/** GET /api/v1/mqtt/connection. */
export type MqttConnection = Answer<'/api/v1/mqtt/connection', 'get'>;

/** What `down/push` and `down/command` are answered with on `down/ack`. */
export interface MqttAck {
  id: string;
  correlationId: string | null;
  devEui: string;
  kind: 'push' | 'command';
  ok: boolean;
  status: number;
  result: Record<string, unknown> | null;
  error: string | null;
}

/** A device the org is owner of record for. Never carries a code or a key. */
export type RegistryEntry = NonNullable<Answer<'/api/v1/device-registry', 'get'>['result']>[number];

/** An entry in the one response that has its claim code in clear. */
export type RegistryLabel = Answer<'/api/v1/devices/{devEui}/release', 'post'>;

export interface RegistryRow {
  devEui: string;
  joinEui?: string;
  appKey: string;
  claimCode?: string;
  serial?: string;
  name?: string;
}

export type ClaimInput =
  | { qr: string; application?: string; deviceProfile?: string; name?: string }
  | { devEui: string; claimCode: string; application?: string; deviceProfile?: string; name?: string };

export type ClaimResult = Answer<'/api/v1/devices/claim', 'post'>;

export type TransferStatus = 'offered' | 'accepting' | 'accepted' | 'declined' | 'cancelled' | 'expired' | 'failed';

export type DeviceTransfer = NonNullable<Answer<'/api/v1/device-transfers', 'get'>['result']>[number];

export type TransferOffer =
  | { toOrg: string; confirm: string; devEui: string; expiresInDays?: number; note?: string }
  | { toOrg: string; confirm: string; application: string; expiresInDays?: number; note?: string };

export type SqlResult = Answer<'/api/v1/sql', 'post'>;
