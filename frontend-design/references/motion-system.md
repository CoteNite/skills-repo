# Minimal Motion Reference

Use this reference when the task needs understated, product-grade motion that fits a minimal interface. Motion should clarify state and hierarchy, never distract from content.

## Principles

- Motion must explain change: open, close, expand, collapse, switch theme, hover, press, focus.
- Keep durations short and consistent.
- Use easing to make movement feel calm and precise.
- Prefer opacity, transform, and subtle scale over large bounces or dramatic overshoot.
- Preserve reduced-motion accessibility.

## Default motion tokens

```css
:root {
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --ease-emphasized: cubic-bezier(0.2, 0, 0, 1);
  --ease-decelerate: cubic-bezier(0, 0, 0, 1);
  --ease-accelerate: cubic-bezier(0.3, 0, 1, 1);

  --duration-instant: 120ms;
  --duration-fast: 180ms;
  --duration-medium: 240ms;
  --duration-slow: 320ms;

  --scale-hover: 1.01;
  --scale-press: 0.985;
  --translate-xs: 2px;
  --translate-sm: 6px;
}
```

## Recommended interaction patterns

### Hover
Use a subtle background, border, shadow, or opacity change. Optional tiny lift for cards.

```css
.interactive-surface {
  transition:
    background-color var(--duration-fast) var(--ease-standard),
    border-color var(--duration-fast) var(--ease-standard),
    color var(--duration-fast) var(--ease-standard),
    box-shadow var(--duration-fast) var(--ease-standard),
    transform var(--duration-fast) var(--ease-standard);
}

.interactive-surface:hover {
  transform: translateY(calc(var(--translate-xs) * -1));
}
```

### Press
Use a tiny scale-down to communicate contact.

```css
.pressable:active {
  transform: scale(var(--scale-press));
}
```

### Focus
Focus should be obvious, clean, and consistent with the ring token.

```css
.focusable:focus-visible {
  outline: none;
  box-shadow: 0 0 0 2px hsl(var(--background)), 0 0 0 4px hsl(var(--ring));
}
```

### Dialog / popover enter
Use a short fade + slight upward motion or scale.

```css
@keyframes fade-in-up {
  from {
    opacity: 0;
    transform: translateY(var(--translate-sm)) scale(0.985);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

@keyframes fade-out-down {
  from {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
  to {
    opacity: 0;
    transform: translateY(var(--translate-sm)) scale(0.985);
  }
}
```

### Accordion / collapsible
Animate height carefully only when necessary. Prefer opacity + transform on inner content when framework constraints make height animation expensive.

### Theme switch
Theme changes should feel smooth but understated.

```css
.theme-transition,
.theme-transition * {
  transition:
    background-color var(--duration-medium) var(--ease-standard),
    border-color var(--duration-medium) var(--ease-standard),
    color var(--duration-medium) var(--ease-standard),
    fill var(--duration-medium) var(--ease-standard),
    stroke var(--duration-medium) var(--ease-standard),
    box-shadow var(--duration-medium) var(--ease-standard);
}
```

## Component motion recommendations

- Buttons: color + border + tiny press scale
- Cards: subtle hover elevation only if clickable
- Inputs: border + ring, no dramatic motion
- Dialogs: fade + translate + slight scale
- Dropdowns: faster than dialogs; keep crisp
- Navigation highlight: use opacity, x-position, or underline motion sparingly
- Tabs: use a precise active indicator instead of splashy transitions

## What to avoid

- Big springy animations in default minimal mode
- Long page-load choreography for simple dashboards or forms
- Large parallax effects
- Repeated floating animations on cards or buttons
- Overusing blur, glow, or motion on every component
- Theme transitions that flash or feel sluggish

## Reduced motion

Always provide a reduced motion path.

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

## Practical rule of thumb

If a motion effect does not improve clarity, feedback, or hierarchy, remove it.
