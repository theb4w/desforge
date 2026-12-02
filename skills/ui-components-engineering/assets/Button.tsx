import React, { forwardRef } from 'react';
import type { ButtonHTMLAttributes, KeyboardEvent, MouseEvent, ReactNode } from 'react';
import styles from './Button.module.css';

export type ButtonVariant = 'primary' | 'secondary' | 'ghost' | 'destructive';
export type ButtonSize = 'sm' | 'md' | 'lg';

export interface ButtonProps
  extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, 'disabled'> {
  /** Semantic visual hierarchy mapped to Tier 3 button design tokens. */
  variant?: ButtonVariant;
  /** Ergonomic size scale. Coarse pointers expand hit area to >= 44px. */
  size?: ButtonSize;
  /** Expands button to 100% of its parent container width. */
  fullWidth?: boolean;
  /** Displays a layout-shift-free spinner overlay and blocks activation. */
  loading?: boolean;
  /** Screen-reader announcement spoken via aria-live="polite" while loading. */
  loadingText?: string;
  /** Hard disables the native button element and removes it from tab order. */
  disabled?: boolean;
  /** Soft disables via aria-disabled="true" while preserving keyboard focusability. */
  softDisabled?: boolean;
  /** Decorative icon rendered before the label. */
  leadingIcon?: ReactNode;
  /** Decorative icon rendered after the label. */
  trailingIcon?: ReactNode;
  /** Button label content. */
  children?: ReactNode;
}

/**
 * Accessible, tokenized Button primitive.
 *
 * - Defaults `type` to `"button"` to prevent accidental form submission.
 * - Preserves intrinsic label width during `loading` to eliminate layout shift (CLS = 0).
 * - Supports both hard `disabled` and keyboard-focusable `softDisabled` (`aria-disabled="true"`).
 */
export const Button = forwardRef<HTMLButtonElement, ButtonProps>(function Button(
  {
    variant = 'primary',
    size = 'md',
    fullWidth = false,
    loading = false,
    loadingText = 'Loading',
    disabled = false,
    softDisabled = false,
    leadingIcon,
    trailingIcon,
    type = 'button',
    className,
    onClick,
    onKeyDown,
    children,
    ...rest
  },
  ref
) {
  const isInactive = disabled || softDisabled || loading;
  const isAriaDisabled = softDisabled || loading;

  const handleClick = (event: MouseEvent<HTMLButtonElement>) => {
    if (isInactive) {
      event.preventDefault();
      event.stopPropagation();
      return;
    }
    onClick?.(event);
  };

  const handleKeyDown = (event: KeyboardEvent<HTMLButtonElement>) => {
    if (isInactive && (event.key === 'Enter' || event.key === ' ')) {
      event.preventDefault();
      event.stopPropagation();
      return;
    }
    onKeyDown?.(event);
  };

  const rootClassName = className ? `${styles.button} ${className}` : styles.button;

  return (
    <button
      ref={ref}
      type={type}
      className={rootClassName}
      disabled={disabled}
      aria-disabled={isAriaDisabled ? 'true' : undefined}
      aria-busy={loading ? 'true' : undefined}
      data-variant={variant}
      data-size={size}
      data-loading={loading ? 'true' : undefined}
      data-disabled={disabled || softDisabled ? 'true' : undefined}
      data-full-width={fullWidth ? 'true' : undefined}
      onClick={handleClick}
      onKeyDown={handleKeyDown}
      {...rest}
    >
      <span className={styles.content} aria-hidden={loading ? 'true' : undefined}>
        {leadingIcon ? (
          <span className={styles.icon} aria-hidden="true">
            {leadingIcon}
          </span>
        ) : null}
        {children !== undefined && children !== null ? (
          <span className={styles.label}>{children}</span>
        ) : null}
        {trailingIcon ? (
          <span className={styles.icon} aria-hidden="true">
            {trailingIcon}
          </span>
        ) : null}
      </span>

      {loading ? (
        <span className={styles.spinnerOverlay} aria-hidden="true">
          <svg
            className={styles.spinner}
            viewBox="0 0 24 24"
            fill="none"
            focusable="false"
            aria-hidden="true"
          >
            <circle
              className={styles.spinnerTrack}
              cx="12"
              cy="12"
              r="9"
              stroke="currentColor"
              strokeWidth="2.5"
            />
            <path
              className={styles.spinnerArc}
              d="M21 12a9 9 0 0 0-9-9"
              stroke="currentColor"
              strokeWidth="2.5"
              strokeLinecap="round"
            />
          </svg>
        </span>
      ) : null}

      <span className={styles.srOnly} role="status" aria-live="polite" aria-atomic="true">
        {loading ? loadingText : ''}
      </span>
    </button>
  );
});

Button.displayName = 'Button';
