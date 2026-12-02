import React, { useCallback, useEffect, useId, useRef, useState } from "react";

export interface ConsentCategories {
  /** Always true: strictly necessary for contract execution, security, and storing privacy choices (LGPD Art. 7 V / II). */
  readonly strictlyNecessary: true;
  /** Optional analytics and performance telemetry (LGPD Art. 7 I — defaults to false). */
  analytics: boolean;
  /** Optional enhanced functionality such as third-party embeds (LGPD Art. 7 I — defaults to false). */
  functional: boolean;
  /** Optional marketing and campaign attribution (LGPD Art. 7 I — defaults to false). */
  marketing: boolean;
}

export type ConsentMethod =
  | "banner_accept_all"
  | "banner_reject_non_essential"
  | "preferences_save"
  | "preferences_revocation";

export type ConsentSourceSurface =
  | "layer1_banner"
  | "preference_center_dialog"
  | "footer_revocation_link";

export interface ConsentReceipt {
  /** Globally unique identifier for auditability (LGPD Art. 8 §2º). */
  readonly consentId: string;
  /** Exact Privacy Policy / Cookie Notice version presented to the user. */
  readonly policyVersion: string;
  /** ISO 8601 UTC timestamp of the user's explicit action. */
  readonly updatedAtIso: string;
  /** BCP 47 locale in which the notice was rendered. */
  readonly locale: string;
  /** Mechanism used to record or revoke consent. */
  readonly method: ConsentMethod;
  /** UI surface where the user took action. */
  readonly sourceSurface: ConsentSourceSurface;
  /** Granular category choices persisted by this transaction. */
  readonly categories: ConsentCategories;
}

export interface ConsentPreferenceCenterProps {
  /** Current policy version string; changing this re-prompts users whose receipt is outdated. */
  policyVersion: string;
  /** BCP 47 locale identifier (for example, "en-US" or "pt-BR"). */
  locale?: string;
  /** URL to Layer 2/3 Privacy Notice and Art. 41 DPO contact details. */
  privacyNoticeUrl: string;
  /** Optional previously persisted consent receipt loaded from storage or backend. */
  initialReceipt?: ConsentReceipt | null;
  /** Callback invoked on every explicit grant, update, or revocation to persist the immutable receipt and gate SDKs. */
  onConsentChange: (receipt: ConsentReceipt) => void;
  /** Optional render prop exposing the 1-click persistent revocation trigger for footer or settings links. */
  renderRevocationTrigger?: (controls: {
    reopenPreferences: () => void;
    currentReceipt: ConsentReceipt | null;
  }) => React.ReactNode;
}

type OptionalCategoryKey = Exclude<keyof ConsentCategories, "strictlyNecessary">;

interface CategoryDefinition {
  readonly key: OptionalCategoryKey;
  readonly label: string;
  readonly legalBasis: string;
  readonly description: string;
  readonly declineConsequence: string;
}

const DEFAULT_CATEGORIES: ConsentCategories = {
  strictlyNecessary: true,
  analytics: false,
  functional: false,
  marketing: false,
};

const OPTIONAL_CATEGORIES: readonly CategoryDefinition[] = [
  {
    key: "analytics",
    label: "Analytics & Performance",
    legalBasis: "Explicit Consent (LGPD Art. 7, I)",
    description:
      "Measures aggregated page load performance and feature usage to help us improve reliability.",
    declineConsequence:
      "If declined, all core features work identically; we will not collect analytics telemetry on your session.",
  },
  {
    key: "functional",
    label: "Enhanced Functionality",
    legalBasis: "Explicit Consent (LGPD Art. 7, I)",
    description:
      "Enables optional conveniences such as embedded third-party video players and saved interface preferences.",
    declineConsequence:
      "If declined, core features remain fully accessible; third-party media embeds stay blocked until explicitly enabled.",
  },
  {
    key: "marketing",
    label: "Marketing & Personalization",
    legalBasis: "Explicit Consent (LGPD Art. 7, I)",
    description:
      "Supports campaign attribution and tailored product announcements across partner channels.",
    declineConsequence:
      "If declined, you retain full product access without behavioral advertising or cross-site campaign tracking.",
  },
];

function createConsentId(): string {
  if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
    return crypto.randomUUID();
  }
  return `consent-${Date.now()}-${Math.random().toString(36).slice(2, 10)}`;
}

/**
 * Shared style token for Layer 1 visual parity:
 * "Accept all" and "Reject non-essential" MUST share identical visual weight,
 * size, border, contrast, and typography (zero Visual Interference).
 */
const PARITY_BUTTON_STYLE: React.CSSProperties = {
  minHeight: "44px",
  minWidth: "168px",
  padding: "10px 18px",
  fontSize: "0.9375rem",
  fontWeight: 600,
  lineHeight: 1.25,
  borderRadius: "var(--radius-md, 6px)",
  border: "1px solid var(--color-border-strong, #1f2937)",
  backgroundColor: "var(--color-surface-contrast, #111827)",
  color: "var(--color-text-on-contrast, #ffffff)",
  cursor: "pointer",
};

const SECONDARY_BUTTON_STYLE: React.CSSProperties = {
  minHeight: "44px",
  padding: "10px 16px",
  fontSize: "0.9375rem",
  fontWeight: 500,
  lineHeight: 1.25,
  borderRadius: "var(--radius-md, 6px)",
  border: "1px solid var(--color-border-default, #4b5563)",
  backgroundColor: "var(--color-surface-default, #ffffff)",
  color: "var(--color-text-primary, #111827)",
  cursor: "pointer",
};

/**
 * Accessible, zero-dark-pattern LGPD Consent Banner and Preference Center Dialog.
 *
 * Enforces:
 * - Layer 1 visual and click-depth parity ("Reject non-essential" === "Accept all")
 * - All optional categories explicitly unchecked (false) by default
 * - WAI-ARIA APG modal dialog semantics, Escape handling, and focus restoration
 * - Immutable versioned ConsentReceipt emission and 1-click revocation hook
 */
export const ConsentPreferenceCenter: React.FC<ConsentPreferenceCenterProps> = ({
  policyVersion,
  locale = "en-US",
  privacyNoticeUrl,
  initialReceipt = null,
  onConsentChange,
  renderRevocationTrigger,
}) => {
  const hasValidReceipt =
    initialReceipt !== null && initialReceipt.policyVersion === policyVersion;

  const [receipt, setReceipt] = useState<ConsentReceipt | null>(
    hasValidReceipt ? initialReceipt : null
  );
  const [isBannerOpen, setIsBannerOpen] = useState<boolean>(!hasValidReceipt);
  const [isDialogOpen, setIsDialogOpen] = useState<boolean>(false);
  const [draftCategories, setDraftCategories] = useState<ConsentCategories>(
    hasValidReceipt && initialReceipt ? initialReceipt.categories : DEFAULT_CATEGORIES
  );
  const [openedFromFooter, setOpenedFromFooter] = useState<boolean>(false);

  const dialogTitleId = useId();
  const dialogDescId = useId();
  const dialogRef = useRef<HTMLDivElement | null>(null);
  const lastFocusedElementRef = useRef<HTMLElement | null>(null);

  const commitConsent = useCallback(
    (
      nextCategories: ConsentCategories,
      method: ConsentMethod,
      sourceSurface: ConsentSourceSurface
    ) => {
      const nextReceipt: ConsentReceipt = {
        consentId: createConsentId(),
        policyVersion,
        updatedAtIso: new Date().toISOString(),
        locale,
        method,
        sourceSurface,
        categories: {
          strictlyNecessary: true,
          analytics: Boolean(nextCategories.analytics),
          functional: Boolean(nextCategories.functional),
          marketing: Boolean(nextCategories.marketing),
        },
      };

      setReceipt(nextReceipt);
      setDraftCategories(nextReceipt.categories);
      setIsBannerOpen(false);
      setIsDialogOpen(false);
      onConsentChange(nextReceipt);
    },
    [locale, onConsentChange, policyVersion]
  );

  const openPreferencesDialog = useCallback(
    (fromFooter: boolean) => {
      lastFocusedElementRef.current =
        document.activeElement instanceof HTMLElement ? document.activeElement : null;
      setDraftCategories(receipt ? receipt.categories : DEFAULT_CATEGORIES);
      setOpenedFromFooter(fromFooter);
      setIsDialogOpen(true);
    },
    [receipt]
  );

  const closePreferencesDialog = useCallback(() => {
    setIsDialogOpen(false);
  }, []);

  const reopenPreferences = useCallback(() => {
    openPreferencesDialog(true);
  }, [openPreferencesDialog]);

  // Focus management, Tab trap, and Escape handling for the Modal Preference Center
  useEffect(() => {
    if (!isDialogOpen) {
      if (lastFocusedElementRef.current) {
        lastFocusedElementRef.current.focus();
        lastFocusedElementRef.current = null;
      }
      return;
    }

    const dialogNode = dialogRef.current;
    if (!dialogNode) {
      return;
    }

    const focusableSelector =
      'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])';
    const focusables = Array.from(
      dialogNode.querySelectorAll<HTMLElement>(focusableSelector)
    );
    if (focusables.length > 0) {
      focusables[0].focus();
    } else {
      dialogNode.focus();
    }

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        event.preventDefault();
        closePreferencesDialog();
        return;
      }

      if (event.key === "Tab") {
        const currentFocusables = Array.from(
          dialogNode.querySelectorAll<HTMLElement>(focusableSelector)
        );
        if (currentFocusables.length === 0) {
          event.preventDefault();
          return;
        }
        const first = currentFocusables[0];
        const last = currentFocusables[currentFocusables.length - 1];

        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
      }
    };

    document.addEventListener("keydown", handleKeyDown);
    return () => {
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, [closePreferencesDialog, isDialogOpen]);

  const toggleOptionalCategory = useCallback((key: OptionalCategoryKey) => {
    setDraftCategories((prev) => ({
      ...prev,
      [key]: !prev[key],
    }));
  }, []);

  const handleBannerReject = () => {
    commitConsent(
      { strictlyNecessary: true, analytics: false, functional: false, marketing: false },
      "banner_reject_non_essential",
      "layer1_banner"
    );
  };

  const handleBannerAcceptAll = () => {
    commitConsent(
      { strictlyNecessary: true, analytics: true, functional: true, marketing: true },
      "banner_accept_all",
      "layer1_banner"
    );
  };

  const handleDialogReject = () => {
    const isRevoking = Boolean(
      receipt &&
        (receipt.categories.analytics ||
          receipt.categories.functional ||
          receipt.categories.marketing)
    );
    commitConsent(
      { strictlyNecessary: true, analytics: false, functional: false, marketing: false },
      isRevoking ? "preferences_revocation" : "preferences_save",
      openedFromFooter ? "footer_revocation_link" : "preference_center_dialog"
    );
  };

  const handleDialogAcceptAll = () => {
    commitConsent(
      { strictlyNecessary: true, analytics: true, functional: true, marketing: true },
      "preferences_save",
      openedFromFooter ? "footer_revocation_link" : "preference_center_dialog"
    );
  };

  const handleDialogSave = () => {
    const previouslyHadConsent = Boolean(
      receipt &&
        (receipt.categories.analytics ||
          receipt.categories.functional ||
          receipt.categories.marketing)
    );
    const revokedAnyCategory = Boolean(
      previouslyHadConsent &&
        receipt &&
        ((receipt.categories.analytics && !draftCategories.analytics) ||
          (receipt.categories.functional && !draftCategories.functional) ||
          (receipt.categories.marketing && !draftCategories.marketing))
    );

    commitConsent(
      draftCategories,
      revokedAnyCategory ? "preferences_revocation" : "preferences_save",
      openedFromFooter ? "footer_revocation_link" : "preference_center_dialog"
    );
  };

  return (
    <>
      {/* Persistent 1-click revocation trigger (LGPD Art. 8 §5º & Art. 18 IX) */}
      {renderRevocationTrigger ? (
        renderRevocationTrigger({ reopenPreferences, currentReceipt: receipt })
      ) : (
        <button
          type="button"
          onClick={reopenPreferences}
          style={{
            background: "transparent",
            border: "none",
            padding: "8px 4px",
            minHeight: "44px",
            color: "var(--color-text-link, #1d4ed8)",
            textDecoration: "underline",
            cursor: "pointer",
            fontSize: "0.875rem",
          }}
        >
          Privacy &amp; Cookie Preferences
        </button>
      )}

      {/* Layer 1 Non-Blocking Consent Banner with Strict Visual & Click-Depth Parity */}
      {isBannerOpen && !isDialogOpen && (
        <section
          role="region"
          aria-label="Privacy and cookie consent banner"
          style={{
            position: "fixed",
            insetInline: 0,
            insetBlockEnd: 0,
            zIndex: 1000,
            padding: "20px 24px",
            backgroundColor: "var(--color-surface-elevated, #ffffff)",
            color: "var(--color-text-primary, #111827)",
            borderTop: "1px solid var(--color-border-strong, #d1d5db)",
            boxShadow: "var(--shadow-lg, 0 -4px 20px rgba(0, 0, 0, 0.12))",
          }}
        >
          <div
            style={{
              maxWidth: "1120px",
              margin: "0 auto",
              display: "flex",
              flexWrap: "wrap",
              gap: "16px",
              alignItems: "center",
              justifyContent: "space-between",
            }}
          >
            <div style={{ flex: "1 1 420px" }}>
              <h2 style={{ margin: "0 0 6px 0", fontSize: "1.0625rem", fontWeight: 700 }}>
                Your privacy choices
              </h2>
              <p style={{ margin: 0, fontSize: "0.9375rem", lineHeight: 1.5 }}>
                We use strictly necessary cookies to keep this service secure and functional.
                With your permission, we also use optional cookies for analytics, functionality,
                and marketing. Core features work identically if you reject optional cookies.{" "}
                <a
                  href={privacyNoticeUrl}
                  style={{
                    color: "var(--color-text-link, #1d4ed8)",
                    textDecoration: "underline",
                  }}
                >
                  Read Privacy Notice
                </a>
                .
              </p>
            </div>

            <div
              role="group"
              aria-label="Consent actions"
              style={{
                display: "flex",
                flexWrap: "wrap",
                gap: "12px",
                alignItems: "center",
              }}
            >
              <button
                type="button"
                onClick={handleBannerReject}
                style={PARITY_BUTTON_STYLE}
                data-testid="consent-banner-reject"
              >
                Reject non-essential
              </button>
              <button
                type="button"
                onClick={handleBannerAcceptAll}
                style={PARITY_BUTTON_STYLE}
                data-testid="consent-banner-accept"
              >
                Accept all
              </button>
              <button
                type="button"
                onClick={() => openPreferencesDialog(false)}
                style={SECONDARY_BUTTON_STYLE}
                data-testid="consent-banner-manage"
              >
                Manage preferences
              </button>
            </div>
          </div>
        </section>
      )}

      {/* Layer 2 Accessible Modal Preference Center */}
      {isDialogOpen && (
        <div
          style={{
            position: "fixed",
            inset: 0,
            zIndex: 1100,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            padding: "16px",
            backgroundColor: "rgba(17, 24, 39, 0.65)",
          }}
        >
          <div
            ref={dialogRef}
            role="dialog"
            aria-modal="true"
            aria-labelledby={dialogTitleId}
            aria-describedby={dialogDescId}
            tabIndex={-1}
            style={{
              width: "100%",
              maxWidth: "640px",
              maxHeight: "90vh",
              overflowY: "auto",
              padding: "24px",
              borderRadius: "var(--radius-lg, 10px)",
              backgroundColor: "var(--color-surface-elevated, #ffffff)",
              color: "var(--color-text-primary, #111827)",
              boxShadow: "var(--shadow-xl, 0 20px 40px rgba(0, 0, 0, 0.25))",
            }}
          >
            <div
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "flex-start",
                gap: "16px",
                marginBottom: "12px",
              }}
            >
              <h2 id={dialogTitleId} style={{ margin: 0, fontSize: "1.25rem", fontWeight: 700 }}>
                Privacy &amp; Cookie Preference Center
              </h2>
              <button
                type="button"
                onClick={closePreferencesDialog}
                aria-label="Close preference center without saving"
                style={{
                  minWidth: "44px",
                  minHeight: "44px",
                  border: "1px solid var(--color-border-default, #9ca3af)",
                  borderRadius: "var(--radius-md, 6px)",
                  backgroundColor: "transparent",
                  color: "var(--color-text-primary, #111827)",
                  fontSize: "1.125rem",
                  cursor: "pointer",
                }}
              >
                ×
              </button>
            </div>

            <p
              id={dialogDescId}
              style={{ margin: "0 0 20px 0", fontSize: "0.9375rem", lineHeight: 1.5 }}
            >
              Choose which optional categories you allow under LGPD (Lei nº 13.709/2018).
              All optional categories are off by default, and you can revoke consent at any
              time from the footer. Policy version: <strong>{policyVersion}</strong>.{" "}
              <a
                href={privacyNoticeUrl}
                style={{
                  color: "var(--color-text-link, #1d4ed8)",
                  textDecoration: "underline",
                }}
              >
                Full Privacy Notice &amp; DPO Contact
              </a>
              .
            </p>

            {/* Strictly Necessary (Locked On — Contract Execution / Legal Obligation) */}
            <div
              style={{
                padding: "16px",
                marginBottom: "12px",
                borderRadius: "var(--radius-md, 6px)",
                border: "1px solid var(--color-border-subtle, #e5e7eb)",
                backgroundColor: "var(--color-surface-subtle, #f9fafb)",
              }}
            >
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  gap: "12px",
                }}
              >
                <div>
                  <strong id="consent-cat-necessary-label">Strictly Necessary</strong>
                  <div style={{ fontSize: "0.8125rem", color: "var(--color-text-secondary, #4b5563)" }}>
                    Contract Execution &amp; Legal Obligation (LGPD Art. 7, V &amp; II)
                  </div>
                </div>
                <button
                  type="button"
                  role="switch"
                  aria-checked="true"
                  aria-disabled="true"
                  aria-labelledby="consent-cat-necessary-label"
                  aria-describedby="consent-cat-necessary-desc"
                  onClick={(event) => event.preventDefault()}
                  style={{
                    minHeight: "36px",
                    padding: "6px 12px",
                    borderRadius: "9999px",
                    border: "1px solid var(--color-border-strong, #6b7280)",
                    backgroundColor: "var(--color-surface-muted, #e5e7eb)",
                    color: "var(--color-text-primary, #111827)",
                    fontSize: "0.8125rem",
                    fontWeight: 600,
                    cursor: "not-allowed",
                  }}
                >
                  Always active
                </button>
              </div>
              <p
                id="consent-cat-necessary-desc"
                style={{ margin: "8px 0 0 0", fontSize: "0.875rem", lineHeight: 1.45 }}
              >
                Required for authentication sessions, security tokens, load balancing, and
                remembering your privacy preferences. Cannot be disabled.
              </p>
            </div>

            {/* Optional Opt-In Categories (Explicitly false by default) */}
            {OPTIONAL_CATEGORIES.map((category) => {
              const isEnabled = draftCategories[category.key];
              const labelId = `consent-cat-${category.key}-label`;
              const descId = `consent-cat-${category.key}-desc`;

              return (
                <div
                  key={category.key}
                  style={{
                    padding: "16px",
                    marginBottom: "12px",
                    borderRadius: "var(--radius-md, 6px)",
                    border: "1px solid var(--color-border-subtle, #e5e7eb)",
                  }}
                >
                  <div
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "center",
                      gap: "12px",
                    }}
                  >
                    <div>
                      <strong id={labelId}>{category.label}</strong>
                      <div
                        style={{
                          fontSize: "0.8125rem",
                          color: "var(--color-text-secondary, #4b5563)",
                        }}
                      >
                        {category.legalBasis}
                      </div>
                    </div>
                    <button
                      type="button"
                      role="switch"
                      aria-checked={isEnabled}
                      aria-labelledby={labelId}
                      aria-describedby={descId}
                      onClick={() => toggleOptionalCategory(category.key)}
                      data-testid={`consent-switch-${category.key}`}
                      style={{
                        minWidth: "76px",
                        minHeight: "36px",
                        padding: "6px 12px",
                        borderRadius: "9999px",
                        border: "1px solid var(--color-border-strong, #1f2937)",
                        backgroundColor: isEnabled
                          ? "var(--color-surface-contrast, #111827)"
                          : "var(--color-surface-default, #ffffff)",
                        color: isEnabled
                          ? "var(--color-text-on-contrast, #ffffff)"
                          : "var(--color-text-primary, #111827)",
                        fontSize: "0.8125rem",
                        fontWeight: 600,
                        cursor: "pointer",
                      }}
                    >
                      {isEnabled ? "On" : "Off"}
                    </button>
                  </div>
                  <p
                    id={descId}
                    style={{ margin: "8px 0 0 0", fontSize: "0.875rem", lineHeight: 1.45 }}
                  >
                    {category.description} {category.declineConsequence}
                  </p>
                </div>
              );
            })}

            {/* Equal-Prominence Footer Actions */}
            <div
              role="group"
              aria-label="Save or update privacy preferences"
              style={{
                display: "flex",
                flexWrap: "wrap",
                gap: "12px",
                justifyContent: "flex-end",
                marginTop: "20px",
                paddingTop: "16px",
                borderTop: "1px solid var(--color-border-subtle, #e5e7eb)",
              }}
            >
              <button
                type="button"
                onClick={handleDialogReject}
                style={PARITY_BUTTON_STYLE}
                data-testid="consent-dialog-reject"
              >
                Reject non-essential
              </button>
              <button
                type="button"
                onClick={handleDialogAcceptAll}
                style={PARITY_BUTTON_STYLE}
                data-testid="consent-dialog-accept"
              >
                Accept all
              </button>
              <button
                type="button"
                onClick={handleDialogSave}
                style={SECONDARY_BUTTON_STYLE}
                data-testid="consent-dialog-save"
              >
                Save preferences
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
};

export default ConsentPreferenceCenter;
