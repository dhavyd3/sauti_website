# Sauti Health design system and operations UI direction

## Scope and reference

This document records the design system now applied across Sauti's public website and investor model, plus future dispatcher, responder and operations screens. The repository does not contain a dispatch console; dispatch-specific screen guidance remains a future product direction.

“Hercules CRM” is treated as the CRM example shown on the official Hercules site. Hercules presents a sales dashboard with active deals, win rate, average deal size, revenue and user roles. Its published materials do not specify a reusable font, weight or spacing system. This direction borrows the CRM's concise overview and role clarity, plus Hercules' separation between an overview and a focused workspace with a persistent switcher. Those patterns are adapted for dispatch, where the active incident and service state must outrank summary metrics.

References: [Hercules CRM example](https://hercules.app/), [Hercules workspace navigation](https://hercules.app/changelog/improved-app-switcher), [Hercules app previews](https://hercules.app/changelog/recent-apps-screenshots).

## Site-wide foundations applied (November 2026)

The site keeps Plus Jakarta Sans and its established black, white and green identity. The shared tokens in `app/globals.css` separate brand colors from reusable semantic roles:

| Role | Current token | Use |
| --- | --- | --- |
| Page / raised surface | `--surface-page`, `--surface-raised` | White page canvas and content surfaces |
| Subtle surface | `--surface-subtle` | Grouped content and form panels |
| Dark surface | `--surface-dark` | News and inverted content bands |
| Primary / secondary text | `--text-primary`, `--text-secondary` | Headings, body copy and metadata |
| Inverse text | `--text-inverse`, `--text-inverse-secondary` | Dark sections |
| Control boundary | `--border-control` | Inputs and small selectable controls |
| Primary action / focus | `--action-primary`, `--focus-color` | Interactive states on light surfaces |
| Inverse focus | `--focus-color-inverse` | Visible focus on dark surfaces |
| Status | `--status-success`, `--status-warning`, `--status-error` and matching `*-surface` tokens | Success, changed assumptions and errors |

Spacing follows a 4px base (`4, 8, 12, 16, 20, 24, 32, 40, 48, 64px`). Controls use an 8px radius, panels 14px, cards 20px, and the brand's main navigation and CTAs retain pill shapes. Body text stays at 16px; the system defines 12px captions, 13px labels, 18px section titles and 22px tertiary headings, with weights 400–800. Tabular numerals are used for model values.

The global system applies to the home, contact, news, privacy and investor routes. Shared changes include a clear 3px focus ring with a contrasting inverse on dark surfaces, visible form boundaries, 44px mobile header actions, deep-green action hover states, consistent status colors, and native smooth anchor scrolling that turns off under reduced motion. The investor workspace adds a clear assumptions/results split, provenance tags, selected scenario states and stale Monte Carlo feedback.

Hercules CRM is used as a structural reference for compact workspace navigation and separating controls from results. Its public material does not define reusable type or spacing tokens; Sauti keeps its own brand tokens.

## Design intent

The interface should feel steady, legible and accountable. Urgency comes from clear priority order and direct wording; the whole screen should not look like an alarm. An operator should be able to answer three questions at a glance:

1. Is the dispatch service connected and current?
2. Which incident needs attention first?
3. What action is safe and available now?

Keep Sauti's existing visual cues: Plus Jakarta Sans, black and white surfaces, and deep green. Use familiar enterprise controls, restrained borders and compact metadata. Save large display type, pill navigation and decorative motion for the public website.

## Foundations

### Color tokens

Define primitive colors once, then use semantic names in screens and components. Keep brand color separate from incident priority; every priority also needs a text label and icon.

| Semantic token | Suggested value | Use |
| --- | --- | --- |
| `surface-app` | `#F5F6F4` | Main work area |
| `surface-panel` | `#FFFFFF` | Incident and detail panels |
| `surface-muted` | `#EDF1ED` | Secondary rows and grouped controls |
| `text-primary` | `#101715` | Titles and essential values |
| `text-secondary` | `#4A5750` | Supporting descriptions |
| `text-muted` | `#66736B` | Timestamps and secondary metadata |
| `border-default` | `#DDE3DE` | Panel boundaries and dividers |
| `brand-action` | `#046B3D` | Primary navigation and safe primary actions |
| `focus-ring` | `#046B3D` | Keyboard focus, with a visible 2px outline |
| `status-urgent` | `#B42318` | Urgent/critical status with icon and label |
| `status-watch` | `#9A5700` | Needs attention, not yet urgent |
| `status-routine` | `#176B45` | Routine/complete status with icon and label |
| `status-info` | `#2457A6` | Informational state |
| `status-unknown` | `#475467` | Unavailable or unconfirmed state |

Never encode priority, connection, assignment or success by color alone. Do not use green to imply that an action is safe or complete until the system has confirmed it.

### Typography

Use Plus Jakarta Sans from the existing Sauti site. Use tabular numerals for times, counts and IDs. Keep a monospace fallback for machine identifiers only; don’t mix a second display font into operational screens.

| Role | Size / line height | Weight | Example |
| --- | --- | --- | --- |
| Screen title | 22 / 30px | 700 | Dispatch, Incidents |
| Section title | 18 / 26px | 600 | Active incident, Available responders |
| Body and action labels | 16 / 24px | 400–600 | Call notes, primary buttons |
| Dense row title | 14 / 20px | 600 | Incident queue item |
| Supporting text | 14 / 20px | 400 | Location and short explanations |
| Metadata | 12 / 16px | 500 | IDs, last sync, source labels |

Use sentence case. Reserve 700 for the most important heading or priority text. Avoid long all-caps labels, thin weights, and tiny text for instructions.

### Spacing and shape

Use a 4px base scale: `4, 8, 12, 16, 24, 32, 40, 48, 64px`.

- 8px between a label and its value; 12px within a compact row.
- 16px inside controls and standard cards; 24px between major groups.
- 32px between screen sections; 40–48px at page boundaries.
- 8px control radius, 10px panel radius; avoid pills for noninteractive labels.
- Use 1px borders and little or no shadow. Keep separators consistent so grouping comes from spacing first.

## Information architecture

Use two levels, taking the useful CRM pattern from overview to focused work:

1. **Operations overview:** service health, current workload and a direct route into a region or active shift.
2. **Dispatch workspace:** one region and live queue, with the selected incident kept in context.
3. **Incident record:** one incident's caller details, triage, responder assignment and event history.

Keep region, role and shift switching in a persistent workspace control. Keep account settings and reports out of the immediate dispatch action area.

## Primary desktop screen: dispatch

At 1440px and wider, use a 60–64px top bar, a 224–240px left navigation, and a flexible three-pane work area. Keep the active incident in the largest pane.

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Sauti / Region switcher       Service: Live · updated 14:32    Shift / User  │
├─────────────┬────────────────┬───────────────────────────┬──────────────────┤
│ Main nav    │ Incident queue │ Active incident           │ Dispatch         │
│ 224–240px   │ 280–320px      │ flexible, about 1.5×      │ 300–340px        │
│             │                │ queue width               │                  │
│ Overview    │ Priority + age │ Caller and location       │ Responder list   │
│ Dispatch    │ Caller / area  │ Triage + source           │ Map / coverage   │
│ Incidents   │ Current state  │ Call notes / timeline      │ Assign / escalate│
│ Responders  │                │                            │                  │
│ Facilities  │                │                            │                  │
└─────────────┴────────────────┴───────────────────────────┴──────────────────┘
```

### Top bar

- Left: Sauti mark, active region/service selector and a short “Dispatch” label.
- Middle or right: explicit connection state and last successful update time.
- Right: shift/operator identity, help and account menu.
- Keep service health visible while the operator is in an incident. A green dot alone is not enough; show “Live”, “Delayed” or “Offline” and a timestamp.

### Incident queue

- Sort by urgency first, then wait time; explain the sort rule in the UI.
- Each row shows priority label, incident age, location, current state and an identifier.
- Give the active row a strong outline or surface change, not just a colored strip.
- Keep filters for state and area visible. Put less-used filters in a drawer.
- Show the queue count and its update time. Don’t reorder the selected incident while the operator is acting on it.

### Active incident

- Start with incident ID, state, opened time and the minimum caller/location details needed for the response.
- Group triage and AI assistance in a distinct panel. Label AI content as a suggestion, show its source and uncertainty where available, and leave the final decision with the dispatcher.
- Keep the call notes and chronological event timeline directly below. Attribute events to the caller, system, AI or operator.
- Put one clear primary action at the end of the next required step. Keep “Escalate” and “Reassign” secondary and explain their effect before committing.

### Dispatch pane

- Show eligible responders as a readable list with name/role, distance or ETA estimate, availability and acknowledgement state. A map is supporting context, never the only way to identify or select a responder.
- Distinguish “offered”, “accepted”, “en route”, “arrived” and “unconfirmed”. Only show “sent” after server acknowledgement.
- Use one primary “Assign responder” action. Put escalation and manual contact options nearby, not behind a menu.
- If no responder is available, show the next allowed escalation path and retain the incident details.

At 1280px, collapse the dispatch pane into a drawer while keeping its summary and primary action visible. Below 1024px, use a compact navigation rail and single-pane incident view. Don’t squeeze three desktop columns into narrow widths.

## Other screens

### Operations overview

Use a short top row for active incidents, responders available, oldest waiting incident and service connection. Follow with the prioritized queue and a modest area/map summary. Each metric needs a time window, source and freshness label. Avoid decorative charts, rankings or large totals that compete with live incidents.

### Incident history and review

Use a searchable, filterable table for closed or historical incidents. Selecting a row opens a detail page with a chronological event log, outcomes, edits and actor attribution. Keep operational facts and inferred analysis visually distinct. Virtualize long history lists only; keep the active queue small and stable.

### Responder mobile screen

- Show one assigned incident at a time with large location, request type, distance and last update.
- One primary action: “Accept request” or “Mark arrived”, depending on the current state.
- Keep “Can’t respond” and “Need help” visible as clear alternatives.
- Keep the current state and connection state at the top. Never make a map pan or tiny marker the only way to act.
- Use 44–48px minimum touch targets for important controls, with spacing between destructive or adjacent actions.

## High-stakes interaction rules

| State | What the screen says | What it must not imply |
| --- | --- | --- |
| Live | “Live · updated 14:32:08 EAT” | That every individual action has been acknowledged |
| Delayed | “Delayed · last update 14:26” | That old status is current |
| Offline | “Offline · assignment not sent” | That a queued action reached a responder |
| Sending | “Sending assignment…” with a stable incident/action ID | That a server response has arrived |
| Acknowledged | “Accepted by [responder] · 14:33” | That later milestones have happened |
| AI suggestion | “Suggested triage: [label]” plus source/uncertainty | That an AI suggestion is a clinician or dispatcher decision |
| Unknown | “Status unavailable” and the last known time | That absence of an error means success |

- Preserve the incident and operator context through refreshes, reconnects and panel changes. Live updates must not steal keyboard focus or move the operator to a different incident.
- Confirm destructive or hard-to-reverse actions such as cancel, close or reassign. Make routine next-step actions direct; provide undo when the underlying action can safely be reversed.
- Give each command a stable ID and prevent double submission. Show pending, acknowledged, rejected and retry states separately.
- If offline actions are supported, label them “queued locally—not sent” until acknowledged. Persist sensitive incident details only with an approved encrypted-storage and expiry policy.
- Keep an append-only activity trail for assignments, triage changes, escalation and closure, with actor and timestamp.
- AI must degrade to a clear manual workflow. Show which information it used and let staff correct it; never silently change triage or dispatch state.
- Use calm empty and error states: “No active incidents” is a normal state; a failed feed names the unavailable service and the last known update.

## Performance and accessibility

- Update only the affected queue rows, incident timeline and responder state. Don’t refresh the entire workspace for each event.
- Give local control feedback immediately, then distinguish the network acknowledgement. Keep actions usable on slower connections and avoid blocking the whole screen on a map or chart.
- Load the map and historical charts after the active incident content. Keep a list-based alternative for map information.
- Avoid animated counters, pulsing alerts and auto-scrolling. Respect reduced motion and make urgent states understandable without animation or sound.
- Target WCAG 2.2 AA. The W3C minimum target-size criterion is 24×24 CSS pixels or sufficient separation; this system deliberately sets important touch controls at 44–48px for field use. [W3C target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum).
- Support keyboard navigation, visible focus, screen-reader labels, 200% zoom, high-contrast modes and text expansion. Announce urgent updates without repeatedly reading every routine refresh.
- Pair color with icon and wording. Keep timestamps in local time with the timezone visible, and show both relative age and exact time for critical events.
- Minimize exposed personal data in shared views and notifications; reveal details according to the operator’s role and the current task.

## Suggested implementation tokens

```css
:root {
  /* Primitive spacing */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;

  /* Semantic surfaces and text */
  --surface-app: #f5f6f4;
  --surface-panel: #ffffff;
  --text-primary: #101715;
  --text-secondary: #4a5750;
  --border-default: #dde3de;
  --action-primary: #046b3d;
  --status-urgent: #b42318;
  --status-watch: #9a5700;
  --status-routine: #176b45;

  /* Typography */
  --font-ui: var(--font-jakarta), -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --text-body: 16px;
  --line-body: 24px;
  --radius-control: 8px;
  --radius-panel: 10px;
}
```

These values are proposed for the future operations product. The current website tokens above are already implemented in the repository. Validate any dispatch-specific status combinations against rendered components before implementation.

## Current route and test coverage

The investor model at `/investors` is the repository's existing app-like workspace. No CRM or dispatch console exists in this repository.

The site was checked against [WCAG 2.2](https://www.w3.org/TR/WCAG22/), the current W3C Recommendation. The September 2026 [WCAG 3.0 publication](https://www.w3.org/TR/wcag3/) is a Working Draft and remains in progress, so it is tracked as emerging guidance rather than a conformance target. Controls use at least the WCAG 2.2 24×24 CSS-pixel minimum or spacing exceptions; important touch controls are larger. [W3C target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum).

Performance targets follow current [Core Web Vitals guidance](https://web.dev/articles/vitals): LCP ≤2.5s, INP ≤200ms and CLS ≤0.1 at the 75th percentile. Lighthouse is a lab audit; its Total Blocking Time values are diagnostic and do not substitute for field INP data.

The production build was audited locally with Lighthouse 13.6.0 on mobile and desktop across `/`, `/contact`, `/news`, `/privacy` and `/investors`. The latest mobile accessibility audit scored 100 on all five routes. Earlier full Lighthouse runs scored 100 for accessibility, Best Practices and SEO on public routes; the investor route intentionally sends `noindex` and therefore does not receive a perfect SEO score. Desktop routes scored 100 in performance, accessibility and Best Practices; the investor route's SEO score reflects the same intentional noindex behavior. Mobile performance ranged from 87–99 while desktop performance scored 100; field Core Web Vitals require real-user data.

The November 2026 accessibility pass adds persistent 3px focus outlines for form fields and sliders, 24×24 country checkboxes, a native modal mobile menu with focus containment and restoration, current-page navigation states, visible required-field instructions, and tab keyboard support for arrows, Home and End. Tab panels can receive focus, and charts expose their figures or point readers to equivalent tables. Browser interaction checks covered menu focus, Escape, route-heading focus, form error descriptions, slider keyboard input and focus outline, tab navigation, and checkbox size. These automated and browser checks do not constitute a full WCAG conformance audit or substitute for testing with disabled users and assistive technologies. Dispatch layouts and interaction rules above remain future product guidance.

The responsive pass follows WCAG 2.2 Reflow at 320 CSS pixels and current flexible-grid/mobile-first practice: [W3C Reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), [MDN responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design). Chromium checked `/`, `/contact`, `/news`, `/privacy`, `/investors` and the not-found page at widths 320, 360, 375, 390, 414, 430, 568×320 landscape, 767, 768, 820, 991, 992, 1024, 1280 and 1440 CSS pixels. No page-level horizontal overflow or visible content outside the viewport was found; wide data tables remain horizontally scrollable inside their own containers. Visual review found the header cramped at 320px, so the mobile header spacing now tightens below 360px while keeping its contact action visible.
