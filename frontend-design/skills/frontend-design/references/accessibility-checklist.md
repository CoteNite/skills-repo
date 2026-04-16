# Accessibility and Interaction Checklist Reference

Use this reference when building or reviewing interfaces to ensure the UI remains accessible, keyboard-friendly, and usable in both light and dark mode. The goal is not just compliance. The goal is to make the interface feel clear and dependable for real users.

## Core principles

- Accessibility is part of the design system, not a finishing pass.
- If a state is visible on hover, there should usually be an equivalent keyboard-accessible state.
- Color alone should not carry essential meaning.
- Reduced motion and readable contrast are part of the default experience.
- Interaction patterns should stay predictable across components.

## Color and contrast

Check that:

- Body text is readable against its surface in both light and dark mode.
- Muted text is still readable, not decorative haze.
- Placeholder text is visibly secondary but still readable.
- Link color remains distinct without becoming visually noisy.
- Border-only inputs remain visible against the background.
- Destructive, success, warning, and info states do not rely only on color; include iconography, labels, or contextual wording when needed.
- Focus ring remains visible on light, dark, and tinted surfaces.

## Keyboard accessibility

Check that:

- All interactive elements can be reached with keyboard navigation.
- Focus order follows the visual and logical order.
- Dialogs trap focus correctly while open.
- Menus, popovers, and dropdowns can be navigated without a mouse.
- Tab panels, accordions, and other composite widgets have sensible keyboard behavior.
- There is no hidden keyboard trap.

## Focus treatment

- Every interactive component needs a clear `:focus-visible` state.
- Focus should not rely on browser defaults if they clash with the system, but custom focus must be at least as clear.
- Avoid removing outlines without a replacement.
- Focus styling should feel like part of the same UI system used for inputs, buttons, and menus.

## Forms

Check that:

- Every field has a visible label or an accessible programmatic label.
- Placeholder text is not used as the only label.
- Required fields are identified clearly.
- Validation errors appear close to the relevant field.
- Error copy explains how to fix the issue.
- Disabled and read-only states are visually distinct.
- Grouped fields use clear headings or legends when needed.

## Motion and reduced motion

Check that:

- Motion helps orientation and feedback instead of creating distraction.
- Theme transitions do not flash or cause visual instability.
- Large entrance animations are avoided for repetitive workflows.
- The interface supports `prefers-reduced-motion: reduce`.
- Important content does not become unusable when animation is disabled.

## Touch and target size

Check that:

- Tap targets are large enough for real interaction.
- Clickable icons are not too small or too close together.
- Dense tables and toolbars still provide usable hit areas.
- Hover-only affordances are not essential on touch devices.

## Typography and readability

Check that:

- Body text uses comfortable line height.
- Paragraph width is readable and not excessively wide.
- Heading hierarchy is consistent and meaningful.
- Uppercase labels remain legible and are not overused.
- Low-contrast text is limited to secondary information only.

## Icons and affordance

Check that:

- Icons that act as controls have labels, tooltips, or accessible names.
- Decorative icons are hidden from assistive technology when appropriate.
- Actions look interactive and non-actions do not falsely imply clickability.
- Status icons are paired with readable text when meaning is important.

## Dialogs, menus, and overlays

Check that:

- Overlays announce context clearly through title and structure.
- Escape and close actions are available where expected.
- Background content is not accidentally interactive while a modal is open.
- Dropdown content is aligned, readable, and dismissible.
- Nested overlays are used sparingly and intentionally.

## Data display

Check that:

- Table headers are clear and associated with the correct cells.
- Numeric data is aligned for comparison.
- Row hover and selection states remain distinct in both themes.
- Charts do not rely solely on color to distinguish series.
- Dense data views still preserve readable spacing.

## Screen reader and semantics

Check that:

- Landmark structure is sensible: header, main, nav, footer when appropriate.
- Buttons are buttons, links are links.
- Form controls expose useful names and states.
- Expanded/collapsed, selected, and disabled states are reflected semantically.
- Repeated interactive elements have distinguishable labels.

## Error, loading, and empty states

Check that:

- Loading states communicate progress or waiting clearly.
- Skeletons do not hide page structure completely.
- Errors explain the problem and the next action.
- Empty states tell the user what they can do next.
- Success feedback is visible but not disruptive.

## Accessibility review checklist

Before shipping, ask:

- Can I use the full interface with keyboard only?
- Is focus always visible?
- Does the UI remain understandable in dark mode?
- Would a color-blind user still understand status and emphasis?
- Does reduced motion preserve usability?
- Do forms explain problems clearly?
- Are overlays predictable and escapable?

If the answer is no to any of these, fix the issue before treating the UI as finished.
