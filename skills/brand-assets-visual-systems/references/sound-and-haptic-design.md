# Sound and Haptic Design

An engineering and psychoacoustic specification for interface audio (Audio UX / sonic branding) and tactile feedback (Haptic UX). This manual establishes acoustic synthesis parameters, loudness budgets, cross-platform haptic grammars (Web, iOS, Android), multimodal synchronization tolerances, and strict WCAG 2.2 accessibility and non-intrusion gates.

---

## 1. Sound Design for Interfaces (Audio UX)

Interface sound reduces visual cognitive load, confirms asynchronous completions, and builds subtle brand recall when engineered with restraint. Poorly engineered audio—piercing frequencies, clipped transients, unrequested autoplay, or repetitive beeps—causes immediate user annoyance and forces permanent muting.

### 1.1 Auditory Taxonomy

Grounded in canonical HCI auditory display literature, classify every UI sound into one of three structural families:

| Family | Foundational Source | Definition | Ideal UI Applications |
| :--- | :--- | :--- | :--- |
| **Earcons** | Blattner, Sumikawa & Greenberg (1989), *Earcons and Icons: Their Structure and Common Design Principles* | Abstract, structured musical motifs using pitch, rhythm, timbre, and register to encode hierarchical system states. | Payment confirmation, notification chimes, state transitions, brand sonic logo, error alerts. |
| **Auditory Icons** | William Gaver (1986), *Auditory Icons: Using Sound in Computer Interfaces* | Everyday real-world metaphorical sounds mapping familiar physical mechanics to digital interactions. | Camera shutter capture, trash/delete paper rustle, mechanical toggle latch, subtle scroll detent click. |
| **Ambient & Spatial Cues** | ISO 12913 Soundscape & Spatial Audio HCI | Low-level continuous audio beds or directional stereo/HRTF cues anchoring spatial orientation. | Voice-assistant listening state, focus-mode soundscapes, spatial XR directional guidance. |

### 1.2 Psychoacoustic Engineering Parameters

Mobile and laptop micro-speakers physically roll off below `200 Hz`, while human hearing exhibits peak sensitivity (and fastest fatigue) between `3,000 Hz` and `4,500 Hz` (ISO 226 equal-loudness contours). Every interface sound must obey these quantitative acoustic boundaries:

1. **ADSR Envelope Design:**
   - **Attack (`5 ms` to `15 ms`):** Fast enough to feel instantaneous and perceptually fused with touch/click input, yet smooth enough to prevent zero-crossing digital click artifacts.
   - **Decay (`40 ms` to `140 ms`):** Crisp exponential decay for micro-interactions (`40–70 ms` for selection ticks; `90–140 ms` for confirmation tones). Never exceed `350 ms` for routine UI feedback.
   - **Sustain (`0.0` to `0.15`):** Routine UI cues should behave as percussive or plucked transients rather than sustained organ tones.
   - **Release (`20 ms` to `80 ms`):** Smooth fade to `-inf dB` (`0.0001` gain in Web Audio exponential ramps) to eliminate tail pops.
2. **Frequency Comfort Zone (`300 Hz` – `3,000 Hz`):**
   - Concentrate fundamental frequencies between `350 Hz` and `1,400 Hz` with gentle harmonic overtones rolling off cleanly above `3,000 Hz` via a low-pass filter (`-12 dB/oct`).
   - Strictly avoid piercing pure sine waves above `4,000 Hz` (causes auditory fatigue and discomfort for neurodivergent and hyperacusis users) and sub-bass energy below `150 Hz` (inaudible on phone speakers, wastes headroom, causes speaker rattle).
3. **Harmonic Interval Semantics:**
   - **Confirmation / Success:** Ascending Major 3rd (frequency ratio `5:4`, e.g., `C5 523.25 Hz → E5 659.25 Hz`) or Perfect 5th (`3:2`, e.g., `C5 → G5 783.99 Hz`). Conveys resolution and positive closure.
   - **Error / Rejection:** Descending Minor 2nd (`16:15`), Tritone (`45:32`), or muted low-mid double thud (`240 Hz → 180 Hz`). Conveys gentle friction without sounding like a punitive alarm siren.
   - **Neutral Selection / Tick:** Short bandpass-filtered impulse or woodblock transient (`800–1,200 Hz`, `15–25 ms` total duration) with no strong melodic pitch so rapid repetition never feels musical or irritating.
   - **Attention / Pending:** Open Perfect 4th (`4:3`) or Suspended 2nd (`9:8`), signaling an unresolved state awaiting user action.
4. **Loudness Normalization (ITU-R BS.1770-4 / EBU R128):**
   - Master standalone UI audio assets to **`-16 LUFS` to `-14 LUFS`** integrated loudness, with True Peak strictly **`<= -1.0 dBTP`** to prevent inter-sample clipping across Bluetooth and mobile DACs.
   - Mix micro-interaction sounds **`-12 dB` to `-18 dB`** quieter than foreground speech, video, or music streams so UI feedback never startles users wearing headphones.

### 1.3 Strict Non-Intrusion and Accessibility Gates

Every audio-enabled interface MUST satisfy four non-negotiable release gates:

1. **Zero Autoplay (WCAG 1.4.2 Audio Control):** NEVER play audio automatically on page load or hover. All Web Audio contexts MUST unlock exclusively inside a direct user activation event (`pointerdown`, `click`, `keydown`).
2. **Explicit Persistent Mute Control:** Provide an accessible, clearly labeled sound-effects toggle (`Sound effects: On/Off`) persisted in user preferences (`localStorage` / account profile), independent of media playback volume.
3. **OS Silent Switch and Sensory Preference Compliance:**
   - On iOS, configure `AVAudioSession` with `.ambient` category so the hardware mute switch silences UI sounds and background music is never interrupted.
   - On all platforms, honor `prefers-reduced-motion: reduce` by suppressing non-essential decorative micro-sounds alongside decorative motion.
4. **Never Audio-Only Feedback:** Deaf, hard-of-hearing, and muted-device users must receive 100% equivalent state feedback through visual transitions and semantic ARIA live regions (`role="status"` / `aria-live="polite"`).

---

## 2. Haptic Feedback Engineering (Tactile UX)

Haptics engage the somatosensory system to make glass touchscreens feel physically responsive. Effective tactile UX relies on tight temporal coupling with visual frames, restrained semantic grammar, and strict anti-fatigue throttling.

### 2.1 Multimodal Synchronization Budget (`<= 30 ms`)

Human cross-modal temporal binding research demonstrates that visual and tactile events are perceived as a single unified physical cause only when their onset delta stays within **`<= 30 ms`** (approximately 2 frames at `60 Hz`). Delays beyond `50 ms` feel sluggish and disconnected.

- **Pre-Warming Actuators:** On iOS, call `generator.prepare()` immediately when a gesture begins (`touchesBegan` / `onPressIn`) so the Taptic Engine wakes before the commit threshold fires.
- **Trigger Timing:** Fire the haptic call synchronously in the same input handler or `requestAnimationFrame` callback that commits the visual state change—never after an asynchronous network round-trip resolves for local UI toggles.

### 2.2 Canonical Cross-Platform Haptic Grammar

Map every tactile event to a semantic intent rather than raw millisecond durations so behavior feels native on every operating system:

| Semantic Intent | UI Trigger Examples | iOS (`UIKit` / `CoreHaptics`) | Android (`HapticFeedbackConstants` / `VibrationEffect`) | Web (`navigator.vibrate`) |
| :--- | :--- | :--- | :--- | :--- |
| **Selection / Tick** | Picker wheel detent, slider step, segmented control scrub | `UISelectionFeedbackGenerator().selectionChanged()` | `CLOCK_TICK` (API 21+) or `SEGMENT_TICK` (API 34+) | `navigator.vibrate(10)` |
| **Impact — Light** | Micro-toggle flip, chip selection, subtle boundary tap | `UIImpactFeedbackGenerator(style: .light).impactOccurred()` | `KEYBOARD_TAP` or `SEGMENT_FREQUENT_TICK` | `navigator.vibrate(12)` |
| **Impact — Medium** | Drag-and-drop snap, pull-to-refresh detent, drawer lock | `UIImpactFeedbackGenerator(style: .medium).impactOccurred()` | `GESTURE_START` / `CONTEXT_CLICK` | `navigator.vibrate(20)` |
| **Impact — Heavy** | Destructive confirmation snap, collision stop, long-press lock | `UIImpactFeedbackGenerator(style: .heavy).impactOccurred()` | `LONG_PRESS` / `GESTURE_END` | `navigator.vibrate(35)` |
| **Notification — Success** | Payment complete, form submitted, FaceID/biometric pass | `UINotificationFeedbackGenerator().notificationOccurred(.success)` | `CONFIRM` (API 30+) | `navigator.vibrate([15, 40, 25])` |
| **Notification — Warning** | Approaching limit, reversible destructive prompt, weak signal | `UINotificationFeedbackGenerator().notificationOccurred(.warning)` | Custom `VibrationEffect.createWaveform([0, 30, 50, 30], [0, 180, 0, 120], -1)` | `navigator.vibrate([30, 50, 30])` |
| **Notification — Error** | Validation failure, invalid PIN, rejected drag target | `UINotificationFeedbackGenerator().notificationOccurred(.error)` | `REJECT` (API 30+) | `navigator.vibrate([20, 30, 20, 30, 40])` |

### 2.3 Platform Limitations, Graceful Degradation, and Fatigue Throttling

1. **iOS Safari Limitation:** WebKit on iOS does **not** implement `navigator.vibrate`. Always guard calls with `typeof navigator !== 'undefined' && typeof navigator.vibrate === 'function'` and degrade silently to crisp visual feedback without throwing errors.
2. **Battery and Sensory Fatigue Throttling:** Rapid scroll events or slider drags firing haptics on every `pointermove` event drain battery and numb fingertip mechanoreceptors. Enforce deterministic per-category cooldown budgets:
   - `selection` ticks: minimum `45 ms` cooldown between pulses.
   - `impact` events: minimum `100 ms` cooldown.
   - `notification` bursts: minimum `250 ms` cooldown.
3. **User Opt-Out and System Respect:** Respect both in-app haptic preferences and OS-level tactile settings (`HapticFeedbackConstants` on Android automatically respects the user's "Touch feedback" system setting when invoked via `view.performHapticFeedback(constant)` without the deprecated `FLAG_IGNORE_GLOBAL_SETTING` flag).

---

## 3. Production Engineering Implementations

### 3.1 TypeScript Web Audio Synthesizer + Vibration Controller

Zero external audio files required: synthesizes clean, band-limited, ADSR-shaped earcons via Web Audio API with gesture unlock, `prefers-reduced-motion` gating, user preference persistence, and cooldown throttling.

```typescript
export type SensoryEvent = 'selection' | 'success' | 'warning' | 'error';

const COOLDOWN_MS: Record<SensoryEvent, number> = {
  selection: 45,
  success: 250,
  warning: 250,
  error: 250,
};

const HAPTIC_PATTERNS: Record<SensoryEvent, number | number[]> = {
  selection: 10,
  success: [15, 40, 25],
  warning: [30, 50, 30],
  error: [20, 30, 20, 30, 40],
};

export class SensoryFeedbackEngine {
  private ctx: AudioContext | null = null;
  private lastFired: Partial<Record<SensoryEvent, number>> = {};
  private soundEnabled: boolean;
  private hapticsEnabled: boolean;

  constructor() {
    this.soundEnabled = this.readPref('desforge:sound-enabled', false);
    this.hapticsEnabled = this.readPref('desforge:haptics-enabled', true);
  }

  private readPref(key: string, fallback: boolean): boolean {
    if (typeof window === 'undefined') return fallback;
    const raw = window.localStorage.getItem(key);
    return raw === null ? fallback : raw === 'true';
  }

  private isReducedMotion(): boolean {
    if (typeof window === 'undefined' || !window.matchMedia) return false;
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  public setSoundEnabled(enabled: boolean): void {
    this.soundEnabled = enabled;
    window.localStorage.setItem('desforge:sound-enabled', String(enabled));
  }

  public setHapticsEnabled(enabled: boolean): void {
    this.hapticsEnabled = enabled;
    window.localStorage.setItem('desforge:haptics-enabled', String(enabled));
  }

  /** Call inside a direct user gesture (click / pointerdown / keydown). */
  public trigger(event: SensoryEvent): void {
    const now = performance.now();
    const prev = this.lastFired[event] ?? 0;
    if (now - prev < COOLDOWN_MS[event]) return;
    this.lastFired[event] = now;

    if (this.isReducedMotion()) return;

    if (this.hapticsEnabled && typeof navigator !== 'undefined' && typeof navigator.vibrate === 'function') {
      navigator.vibrate(HAPTIC_PATTERNS[event]);
    }

    if (this.soundEnabled) {
      this.playEarcon(event);
    }
  }

  private ensureContext(): AudioContext | null {
    if (typeof window === 'undefined') return null;
    const AudioCtx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
    if (!AudioCtx) return null;
    if (!this.ctx) this.ctx = new AudioCtx();
    if (this.ctx.state === 'suspended') {
      void this.ctx.resume();
    }
    return this.ctx;
  }

  private playEarcon(event: SensoryEvent): void {
    const ctx = this.ensureContext();
    if (!ctx) return;

    const now = ctx.currentTime;
    if (event === 'selection') {
      this.scheduleTone(ctx, 960, now, 0.006, 0.024, 0.06, 'triangle');
    } else if (event === 'success') {
      // Ascending Major 3rd (C5 -> E5), band-limited, -16 dB micro-UI level
      this.scheduleTone(ctx, 523.25, now, 0.008, 0.09, 0.12, 'sine');
      this.scheduleTone(ctx, 659.25, now + 0.075, 0.008, 0.13, 0.14, 'sine');
    } else if (event === 'warning') {
      // Suspended 2nd double pulse (D5 -> E5 -> D5 muted)
      this.scheduleTone(ctx, 587.33, now, 0.01, 0.08, 0.11, 'triangle');
      this.scheduleTone(ctx, 523.25, now + 0.1, 0.01, 0.1, 0.11, 'triangle');
    } else if (event === 'error') {
      // Descending Minor 2nd low-mid gentle rejection
      this.scheduleTone(ctx, 311.13, now, 0.008, 0.08, 0.13, 'triangle');
      this.scheduleTone(ctx, 293.66, now + 0.09, 0.008, 0.12, 0.13, 'triangle');
    }
  }

  private scheduleTone(
    ctx: AudioContext,
    freqHz: number,
    startTime: number,
    attackSec: number,
    decaySec: number,
    peakGain: number,
    type: OscillatorType
  ): void {
    const osc = ctx.createOscillator();
    const filter = ctx.createBiquadFilter();
    const gain = ctx.createGain();

    osc.type = type;
    osc.frequency.setValueAtTime(freqHz, startTime);

    filter.type = 'lowpass';
    filter.frequency.setValueAtTime(2800, startTime);

    gain.gain.setValueAtTime(0.0001, startTime);
    gain.gain.linearRampToValueAtTime(peakGain, startTime + attackSec);
    gain.gain.exponentialRampToValueAtTime(0.0001, startTime + attackSec + decaySec);

    osc.connect(filter);
    filter.connect(gain);
    gain.connect(ctx.destination);

    osc.start(startTime);
    osc.stop(startTime + attackSec + decaySec + 0.02);
  }
}
```

### 3.2 iOS Swift Implementation (`UIKit` Haptics + Ambient Audio Session)

```swift
import AVFoundation
import UIKit

@MainActor
final class SensoryFeedbackManager {
    private let selectionGenerator = UISelectionFeedbackGenerator()
    private let impactMedium = UIImpactFeedbackGenerator(style: .medium)
    private let notificationGenerator = UINotificationFeedbackGenerator()

    func configureAmbientAudio() {
        // Respects hardware silent switch and never interrupts background music
        try? AVAudioSession.sharedInstance().setCategory(.ambient, mode: .default)
    }

    func prepareForGesture() {
        guard !UIAccessibility.isReduceMotionEnabled else { return }
        selectionGenerator.prepare()
        impactMedium.prepare()
    }

    func triggerSelection() {
        guard !UIAccessibility.isReduceMotionEnabled else { return }
        selectionGenerator.selectionChanged()
    }

    func triggerImpact() {
        guard !UIAccessibility.isReduceMotionEnabled else { return }
        impactMedium.impactOccurred()
    }

    func triggerNotification(_ type: UINotificationFeedbackGenerator.FeedbackType) {
        guard !UIAccessibility.isReduceMotionEnabled else { return }
        notificationGenerator.notificationOccurred(type)
    }
}
```

### 3.3 Android Kotlin Implementation (`HapticFeedbackConstants` + `VibrationEffect`)

```kotlin
import android.os.Build
import android.os.VibrationEffect
import android.os.Vibrator
import android.view.HapticFeedbackConstants
import android.view.View

object SensoryHaptics {
    fun selectionTick(view: View) {
        val constant = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
            HapticFeedbackConstants.SEGMENT_TICK
        } else {
            HapticFeedbackConstants.CLOCK_TICK
        }
        // Automatically respects system "Touch feedback" preference
        view.performHapticFeedback(constant)
    }

    fun confirmSuccess(view: View) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            view.performHapticFeedback(HapticFeedbackConstants.CONFIRM)
        } else {
            view.performHapticFeedback(HapticFeedbackConstants.VIRTUAL_KEY)
        }
    }

    fun rejectError(view: View) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            view.performHapticFeedback(HapticFeedbackConstants.REJECT)
        } else {
            view.performHapticFeedback(HapticFeedbackConstants.LONG_PRESS)
        }
    }

    fun warningWaveform(vibrator: Vibrator) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O && vibrator.hasAmplitudeControl()) {
            val effect = VibrationEffect.createWaveform(
                longArrayOf(0L, 30L, 50L, 30L),
                intArrayOf(0, 180, 0, 120),
                -1
            )
            vibrator.vibrate(effect)
        }
    }
}
```

---

## 4. Good vs. Bad Engineering Patterns

| Dimension | Good Implementation | Bad Implementation |
| :--- | :--- | :--- |
| **Audio Initiation** | Sound effects default to off or opt-in, unlocked strictly on user gesture, with persistent mute toggle. | Autoplaying background chimes or hover beeps on landing page load (violates WCAG 1.4.2). |
| **Acoustic Profile** | `523 Hz → 659 Hz` sine/triangle earcon, `8 ms` attack, `110 ms` decay, `-16 LUFS`, low-passed at `2.8 kHz`. | Unfiltered `5,200 Hz` square wave beep at `0 dBFS` with `0 ms` attack causing harsh speaker clipping. |
| **Haptic Timing** | `prepare()` called on `touchesBegan`; haptic fires within `<= 16 ms` of visual state snap. | Haptic fires `220 ms` late after a network response resolves on a local toggle switch. |
| **Scroll Throttling** | `45 ms` cooldown between selection ticks so rapid flick-scrolling feels crisp without buzzing. | Calling `navigator.vibrate(25)` on every `scroll` event, turning the phone into a continuous buzzer. |
| **Audio Session (iOS)** | `AVAudioSession.Category.ambient` respects hardware silent switch and coexists with podcasts/music. | `.playback` category for button clicks, abruptly pausing the user's Spotify stream on every tap. |

---

## 5. Anti-Patterns and Failure Modes

1. **The Alarm-Siren Error Sound:** Playing loud, high-pitched buzzer tones for routine form validation errors. *Failure Mode:* Triggers social embarrassment in public spaces or open offices, causing users to mute the entire device or abandon the product.
2. **Audio-Only State Signaling:** Relying solely on a chime to indicate a background upload finished or a chat message arrived without updating the DOM or ARIA live region. *Failure Mode:* Deaf, hard-of-hearing, and muted users miss critical workflow completions.
3. **Uncaught `navigator.vibrate` Crashes on iOS Safari:** Calling `navigator.vibrate()` without feature detection. *Failure Mode:* Throws `TypeError: navigator.vibrate is not a function`, breaking downstream button click handlers in Safari.
4. **Ignoring `prefers-reduced-motion`:** Suppressing visual animations for vestibular/sensory-sensitive users while continuing to fire aggressive haptic bursts and micro-interaction audio ticks. *Failure Mode:* Causes sensory overload for neurodivergent users who explicitly opted into a calm interface.
5. **Unnormalized Asset Loudness:** Mixing third-party sound effects mastered at `-4 LUFS` alongside custom UI clicks at `-22 LUFS`. *Failure Mode:* Unpredictable volume jumps startle headphone users and break perceived product craft.
