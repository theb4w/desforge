/**
 * Cookieless Privacy-First Behavioral Analytics SDK & Event Contracts
 *
 * Enforces:
 * - Zero cookies, zero localStorage/sessionStorage persistence, zero PII
 * - Strict object_action discriminated union event schemas
 * - Automated URL & string PII scrubbing before serialization
 * - Zero-INP batched delivery via requestIdleCallback + navigator.sendBeacon
 * - Deterministic Rage Click & Dead Click UX frustration detectors
 */

export type ViewportBucket = "xs" | "sm" | "md" | "lg" | "xl";

export type FunnelStage =
  | "landing"
  | "value_interaction"
  | "setup_moment"
  | "aha_moment"
  | "habit_moment";

export type FrustrationKind =
  | "rage_click"
  | "dead_click"
  | "error_click"
  | "navigation_thrash";

export type CWVMetricName = "LCP" | "INP" | "CLS" | "TTFB";
export type CWVRating = "good" | "needs-improvement" | "poor";

export interface BaseEventEnvelope {
  /** Schema version matching assets/cookieless-analytics-schema.json */
  readonly schema_version: "1.0.0";
  /** UTC epoch milliseconds rounded to nearest second to limit timing fingerprinting */
  readonly ts_ms: number;
  /** Parameterized route template (never raw URL with IDs or query tokens) */
  readonly route_pattern: string;
  /** Coarse viewport bucket */
  readonly viewport_bucket: ViewportBucket;
}

export interface PageViewedEvent extends BaseEventEnvelope {
  readonly event_name: "page_viewed";
  readonly properties: {
    readonly referrer_domain: string | null;
    readonly utm_source?: string;
    readonly utm_medium?: string;
    readonly utm_campaign?: string;
  };
}

export interface FunnelStepCompletedEvent extends BaseEventEnvelope {
  readonly event_name: "funnel_step_completed";
  readonly properties: {
    readonly funnel_id: string;
    readonly stage: FunnelStage;
    readonly step_index: number;
    readonly step_name: string;
    readonly elapsed_ms: number;
  };
}

export interface FeatureInteractedEvent extends BaseEventEnvelope {
  readonly event_name: "feature_interacted";
  readonly properties: {
    readonly feature_id: string;
    readonly action_type: "open" | "apply" | "toggle" | "submit" | "export" | "dismiss";
    readonly duration_ms?: number;
  };
}

export interface FrustrationDetectedEvent extends BaseEventEnvelope {
  readonly event_name: "frustration_detected";
  readonly properties: {
    readonly frustration_kind: FrustrationKind;
    readonly target_selector: string;
    readonly occurrence_count: number;
    readonly window_ms: number;
  };
}

export interface FormFieldAbandonedEvent extends BaseEventEnvelope {
  readonly event_name: "form_field_abandoned";
  readonly properties: {
    readonly form_id: string;
    readonly field_id: string;
    readonly refill_count: number;
    readonly validation_error_count: number;
    readonly focus_duration_ms: number;
  };
}

export interface CWVMetricReportedEvent extends BaseEventEnvelope {
  readonly event_name: "cwv_metric_reported";
  readonly properties: {
    readonly metric_name: CWVMetricName;
    readonly value: number;
    readonly rating: CWVRating;
    readonly navigation_type: string;
    readonly attribution_target: string;
  };
}

export interface ExperimentExposedEvent extends BaseEventEnvelope {
  readonly event_name: "experiment_exposed";
  readonly properties: {
    readonly experiment_id: string;
    readonly variant_id: string;
    readonly assignment_source: "edge" | "server";
  };
}

export type CookielessAnalyticsEvent =
  | PageViewedEvent
  | FunnelStepCompletedEvent
  | FeatureInteractedEvent
  | FrustrationDetectedEvent
  | FormFieldAbandonedEvent
  | CWVMetricReportedEvent
  | ExperimentExposedEvent;

export interface AnalyticsBatchPayload {
  readonly schema_version: "1.0.0";
  readonly site_id: string;
  readonly events: readonly CookielessAnalyticsEvent[];
}

// ---------------------------------------------------------------------------
// Strict PII Scrubbing & Route Parameterization
// ---------------------------------------------------------------------------

const FORBIDDEN_PII_KEYS = new Set<string>([
  "email",
  "phone",
  "telephone",
  "mobile",
  "name",
  "full_name",
  "first_name",
  "last_name",
  "cpf",
  "cnpj",
  "ssn",
  "address",
  "street",
  "zip",
  "ip",
  "ip_address",
  "password",
  "passwd",
  "secret",
  "token",
  "access_token",
  "refresh_token",
  "credit_card",
  "card_number",
  "cvv",
  "user_id",
  "raw_input"
]);

const EMAIL_RE = /[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/gi;
const JWT_RE = /eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}/g;
const SSN_RE = /\b\d{3}-\d{2}-\d{4}\b/g;
const CPF_RE = /\b\d{3}\.\d{3}\.\d{3}-\d{2}\b/g;
const CARD_RE = /\b(?:\d[ -]*?){13,19}\b/g;
const PHONE_RE = /(?:\+?\d{1,3}[\s.-])?(?:\(?\d{2,3}\)?[\s.-])\d{4,5}[\s.-]\d{4}\b/g;
const UUID_SEGMENT_RE =
  /\/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}(?=\/|$)/gi;
const NUMERIC_SEGMENT_RE = /\/\d{3,}(?=\/|$)/g;

export function scrubPiiString(value: string, maxLength = 128): string {
  const redacted = value
    .replace(JWT_RE, "[REDACTED_TOKEN]")
    .replace(EMAIL_RE, "[REDACTED_EMAIL]")
    .replace(CPF_RE, "[REDACTED_ID]")
    .replace(SSN_RE, "[REDACTED_ID]")
    .replace(CARD_RE, "[REDACTED_CARD]")
    .replace(PHONE_RE, "[REDACTED_PHONE]");

  return redacted.slice(0, maxLength);
}

export function sanitizeRoutePattern(pathname: string): string {
  const cleanPath = pathname.split("?")[0].split("#")[0] || "/";
  const normalized = cleanPath
    .replace(EMAIL_RE, ":email")
    .replace(UUID_SEGMENT_RE, "/:id")
    .replace(NUMERIC_SEGMENT_RE, "/:id");

  return scrubPiiString(normalized.startsWith("/") ? normalized : `/${normalized}`, 128);
}

export function assertNoForbiddenPiiKeys(record: Record<string, unknown>): void {
  for (const key of Object.keys(record)) {
    if (FORBIDDEN_PII_KEYS.has(key.toLowerCase())) {
      throw new Error(`Forbidden PII key detected in analytics payload: "${key}"`);
    }
  }
}

export function getViewportBucket(width: number): ViewportBucket {
  if (width < 480) return "xs";
  if (width < 768) return "sm";
  if (width < 1024) return "md";
  if (width < 1440) return "lg";
  return "xl";
}

// ---------------------------------------------------------------------------
// Zero-INP Cookieless Beacon Queue
// ---------------------------------------------------------------------------

export interface CookielessQueueConfig {
  readonly endpoint: string;
  readonly siteId: string;
  readonly maxBatchSize?: number;
  readonly flushIntervalMs?: number;
}

export class CookielessAnalyticsQueue {
  private readonly endpoint: string;
  private readonly siteId: string;
  private readonly maxBatchSize: number;
  private readonly flushIntervalMs: number;
  private buffer: CookielessAnalyticsEvent[] = [];
  private flushTimer: ReturnType<typeof setTimeout> | null = null;
  private boundOnVisibilityChange: (() => void) | null = null;
  private boundOnPageHide: (() => void) | null = null;

  constructor(config: CookielessQueueConfig) {
    this.endpoint = config.endpoint;
    this.siteId = config.siteId;
    this.maxBatchSize = config.maxBatchSize ?? 10;
    this.flushIntervalMs = config.flushIntervalMs ?? 5000;
    this.bindLifecycleFlushes();
  }

  public enqueue(event: CookielessAnalyticsEvent): void {
    assertNoForbiddenPiiKeys(event.properties as Record<string, unknown>);
    const sanitizedEvent = this.sanitizeEvent(event);
    this.buffer.push(sanitizedEvent);

    if (this.buffer.length >= this.maxBatchSize) {
      this.scheduleIdleFlush();
    } else if (this.flushTimer === null) {
      this.flushTimer = setTimeout(() => {
        this.flushTimer = null;
        this.scheduleIdleFlush();
      }, this.flushIntervalMs);
    }
  }

  public flushNow(): void {
    if (this.flushTimer !== null) {
      clearTimeout(this.flushTimer);
      this.flushTimer = null;
    }
    if (this.buffer.length === 0) return;

    const batch = this.buffer.splice(0, this.buffer.length);
    const body: AnalyticsBatchPayload = {
      schema_version: "1.0.0",
      site_id: this.siteId,
      events: batch
    };
    const serialized = JSON.stringify(body);

    if (typeof navigator !== "undefined" && typeof navigator.sendBeacon === "function") {
      const blob = new Blob([serialized], { type: "application/json" });
      if (navigator.sendBeacon(this.endpoint, blob)) {
        return;
      }
    }

    if (typeof fetch === "function") {
      void fetch(this.endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: serialized,
        keepalive: true,
        credentials: "omit"
      }).catch(() => {
        // Silently ignore transport failures so UX is never disrupted
      });
    }
  }

  public destroy(): void {
    this.flushNow();
    if (typeof document !== "undefined" && this.boundOnVisibilityChange) {
      document.removeEventListener("visibilitychange", this.boundOnVisibilityChange);
    }
    if (typeof window !== "undefined" && this.boundOnPageHide) {
      window.removeEventListener("pagehide", this.boundOnPageHide);
    }
  }

  private scheduleIdleFlush(): void {
    const idleApi = globalThis as unknown as {
      requestIdleCallback?: (cb: () => void, opts?: { timeout: number }) => number;
    };
    if (typeof idleApi.requestIdleCallback === "function") {
      idleApi.requestIdleCallback(() => this.flushNow(), { timeout: 1000 });
    } else {
      setTimeout(() => this.flushNow(), 0);
    }
  }

  private bindLifecycleFlushes(): void {
    if (typeof document !== "undefined") {
      this.boundOnVisibilityChange = () => {
        if (document.visibilityState === "hidden") {
          this.flushNow();
        }
      };
      document.addEventListener("visibilitychange", this.boundOnVisibilityChange);
    }
    if (typeof window !== "undefined") {
      this.boundOnPageHide = () => this.flushNow();
      window.addEventListener("pagehide", this.boundOnPageHide);
    }
  }

  private sanitizeEvent(event: CookielessAnalyticsEvent): CookielessAnalyticsEvent {
    const sanitizedProps: Record<string, unknown> = {};
    for (const [k, v] of Object.entries(event.properties)) {
      sanitizedProps[k] = typeof v === "string" ? scrubPiiString(v, 120) : v;
    }
    return {
      ...event,
      ts_ms: Math.floor(event.ts_ms / 1000) * 1000,
      route_pattern: sanitizeRoutePattern(event.route_pattern),
      properties: sanitizedProps
    } as CookielessAnalyticsEvent;
  }
}

// ---------------------------------------------------------------------------
// Deterministic UX Frustration Detectors (Rage Click & Dead Click)
// ---------------------------------------------------------------------------

interface ClickSample {
  readonly x: number;
  readonly y: number;
  readonly ts: number;
}

export function buildSafeSelector(el: Element): string {
  const analyticsId = el.getAttribute("data-analytics-id");
  if (analyticsId) {
    return scrubPiiString(`[data-analytics-id="${analyticsId}"]`, 100);
  }
  const tag = el.tagName.toLowerCase();
  const role = el.getAttribute("role");
  return role ? `${tag}[role="${scrubPiiString(role, 32)}"]` : tag;
}

export function attachFrustrationDetectors(
  queue: CookielessAnalyticsQueue,
  getRoutePattern: () => string
): () => void {
  if (typeof document === "undefined" || typeof window === "undefined") {
    return () => {};
  }

  const RAGE_CLICK_THRESHOLD = 3;
  const RAGE_WINDOW_MS = 1000;
  const RAGE_RADIUS_SQ = 30 * 30;
  const DEAD_CLICK_OBSERVE_MS = 300;

  let recentClicks: ClickSample[] = [];

  const handleClick = (event: MouseEvent): void => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;

    // Exclude explicitly repeatable controls (quantity steppers, carousels, pagination)
    if (target.closest('[data-analytics-repeatable="true"]')) {
      return;
    }

    const now = Date.now();
    recentClicks = recentClicks.filter((sample) => now - sample.ts <= RAGE_WINDOW_MS);
    recentClicks.push({ x: event.clientX, y: event.clientY, ts: now });

    const cluster = recentClicks.filter((sample) => {
      const dx = sample.x - event.clientX;
      const dy = sample.y - event.clientY;
      return dx * dx + dy * dy <= RAGE_RADIUS_SQ;
    });

    const selector = buildSafeSelector(target);

    if (cluster.length >= RAGE_CLICK_THRESHOLD) {
      recentClicks = [];
      queue.enqueue({
        schema_version: "1.0.0",
        ts_ms: now,
        route_pattern: getRoutePattern(),
        viewport_bucket: getViewportBucket(window.innerWidth),
        event_name: "frustration_detected",
        properties: {
          frustration_kind: "rage_click",
          target_selector: selector,
          occurrence_count: cluster.length,
          window_ms: RAGE_WINDOW_MS
        }
      });
      return;
    }

    // Dead Click check: only inspect interactive-looking targets, skip text selections
    const selection = window.getSelection();
    if (selection && selection.toString().length > 0) return;

    const computedCursor = window.getComputedStyle(target).cursor;
    const looksInteractive =
      computedCursor === "pointer" ||
      target.matches("button, a, [role='button'], summary, [tabindex]");
    if (!looksInteractive || target.getAttribute("aria-disabled") === "true") return;

    const initialHref = window.location.href;
    const initialActive = document.activeElement;
    let observedChange = false;

    const observer = new MutationObserver(() => {
      observedChange = true;
    });
    observer.observe(document.body, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ["aria-expanded", "aria-selected", "aria-checked", "open", "class", "data-state"]
    });

    setTimeout(() => {
      observer.disconnect();
      const navigated = window.location.href !== initialHref;
      const focusMoved = document.activeElement !== initialActive;
      if (!observedChange && !navigated && !focusMoved) {
        queue.enqueue({
          schema_version: "1.0.0",
          ts_ms: Date.now(),
          route_pattern: getRoutePattern(),
          viewport_bucket: getViewportBucket(window.innerWidth),
          event_name: "frustration_detected",
          properties: {
            frustration_kind: "dead_click",
            target_selector: selector,
            occurrence_count: 1,
            window_ms: DEAD_CLICK_OBSERVE_MS
          }
        });
      }
    }, DEAD_CLICK_OBSERVE_MS);
  };

  document.addEventListener("click", handleClick, { passive: true });
  return () => {
    document.removeEventListener("click", handleClick);
  };
}
