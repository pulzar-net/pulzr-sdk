import type { Answer } from '../core.js';
import type { Core } from '../core.js';
import type { DeliveryStatus, Webhook, WebhookDelivery, WebhookInput, WebhookUpdate } from '../types.js';

export class Webhooks {
  constructor(private readonly core: Core) {}

  async list(opts: { signal?: AbortSignal } = {}): Promise<Webhook[]> {
    const page = await this.core.call('get', '/api/v1/webhooks', undefined, opts);
    return page.result;
  }

  /** The response is the only time the signing secret is shown. Org admin. */
  create(input: WebhookInput, opts: { signal?: AbortSignal } = {}): Promise<Answer<'/api/v1/webhooks', 'post'>> {
    return this.core.call('post', '/api/v1/webhooks', undefined, { ...opts, body: input });
  }

  get(id: string, opts: { signal?: AbortSignal } = {}): Promise<Answer<'/api/v1/webhooks/{webhookId}', 'get'>> {
    return this.core.call('get', '/api/v1/webhooks/{webhookId}', { webhookId: id }, opts);
  }

  /** Disabling abandons what the endpoint was still owed; enabling resets its failure count. */
  update(id: string, changes: WebhookUpdate, opts: { signal?: AbortSignal } = {}): Promise<Answer<'/api/v1/webhooks/{webhookId}', 'patch'>> {
    return this.core.call('patch', '/api/v1/webhooks/{webhookId}', { webhookId: id }, { ...opts, body: changes });
  }

  async delete(id: string, opts: { signal?: AbortSignal } = {}): Promise<void> {
    await this.core.call('delete', '/api/v1/webhooks/{webhookId}', { webhookId: id }, opts);
  }

  /** A new secret. The old one keeps signing beside it until `previousSecretExpiresAt`. */
  rotateSecret(
    id: string,
    opts: { signal?: AbortSignal } = {},
  ): Promise<{ id: string; secret: string; previousSecretExpiresAt: string }> {
    return this.core.call('post', '/api/v1/webhooks/{webhookId}/rotate-secret', { webhookId: id }, opts);
  }

  /** Queue a `webhook.test` delivery to this endpoint alone. */
  test(id: string, opts: { signal?: AbortSignal } = {}): Promise<{ deliveryId: string; eventId: string }> {
    return this.core.call('post', '/api/v1/webhooks/{webhookId}/test', { webhookId: id }, opts);
  }

  /** Newest first. `limit` 1 to 200, default 50. */
  async deliveries(
    id: string,
    query: { status?: DeliveryStatus; limit?: number } = {},
    opts: { signal?: AbortSignal } = {},
  ): Promise<WebhookDelivery[]> {
    const page = await this.core.call('get', '/api/v1/webhooks/{webhookId}/deliveries', { webhookId: id }, { ...opts, query: { ...query } });
    return page.result;
  }

  retryDelivery(deliveryId: string, opts: { signal?: AbortSignal } = {}): Promise<{ id: string; status: 'pending' }> {
    return this.core.call('post', '/api/v1/webhooks/deliveries/{deliveryId}/retry', { deliveryId }, opts);
  }
}
