# Design Tokens Reference

Use this reference when the task needs a practical token scale for building a consistent minimal interface. These values are tuned for calm product UIs with shadcn-inspired neutrality and strong system coherence.

## Token philosophy

- Start with a small, stable scale.
- Reuse tokens instead of introducing ad hoc values.
- Let spacing and type do most of the hierarchy work.
- Keep radius and shadow restrained.
- Preserve parity between light and dark themes.

## Spacing scale

Use a compact but flexible spacing system:

```css
:root {
  --space-1: 0.25rem;  /* 4px */
  --space-2: 0.5rem;   /* 8px */
  --space-3: 0.75rem;  /* 12px */
  --space-4: 1rem;     /* 16px */
  --space-5: 1.25rem;  /* 20px */
  --space-6: 1.5rem;   /* 24px */
  --space-8: 2rem;     /* 32px */
  --space-10: 2.5rem;  /* 40px */
  --space-12: 3rem;    /* 48px */
  --space-16: 4rem;    /* 64px */
}
```

### Spacing guidance

- Use `space-2` to `space-4` inside compact controls.
- Use `space-4` to `space-6` for cards and form groups.
- Use `space-8` to `space-12` for page sections.
- Prefer repeating the same gap values across the page instead of many near-duplicate numbers.

## Radius scale

Keep corners soft but disciplined.

```css
:root {
  --radius-sm: 0.375rem;
  --radius-md: 0.5rem;
  --radius-lg: 0.75rem;
  --radius-xl: 1rem;
  --radius-full: 9999px;
}
```

### Radius guidance

- Inputs, small buttons, and badges: `radius-sm` or `radius-md`
- Cards, dropdowns, and dialogs: `radius-lg`
- Feature callouts or special panels: `radius-xl` only when justified
- Avoid mixing sharp, rounded, and pill shapes randomly in one screen

## Shadow scale

Prefer subtle depth. In many cases, border + tonal contrast is enough.

```css
:root {
  --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.08), 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 8px 24px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 16px 40px rgba(15, 23, 42, 0.12);
  --shadow-xl: 0 20px 48px rgba(15, 23, 42, 0.14);
}
```

### Shadow guidance

- Static cards often need only `shadow-xs` or no shadow.
- Menus and popovers can use `shadow-sm`.
- Dialogs can use `shadow-md`.
- Reserve `shadow-lg` and `shadow-xl` for major overlays only.
- In dark mode, prefer tonal separation and borders before increasing blur strength.

## Typography scale

Use a clean, readable type system for product UI.

```css
:root {
  --text-xs: 0.75rem;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.125rem;
  --text-xl: 1.25rem;
  --text-2xl: 1.5rem;
  --text-3xl: 1.875rem;

  --leading-tight: 1.2;
  --leading-snug: 1.35;
  --leading-normal: 1.5;
  --leading-relaxed: 1.65;
}
```

### Typography guidance

- Use `text-sm` for dense metadata and control labels.
- Use `text-base` for body copy.
- Use `text-lg` and `text-xl` for section headers.
- Use `text-2xl` or `text-3xl` selectively for page headers and hero statements.
- Avoid jumping across too many sizes in one screen.

## Font weight recommendations

```css
:root {
  --font-regular: 400;
  --font-medium: 500;
  --font-semibold: 600;
  --font-bold: 700;
}
```

- Body text: `400`
- Labels and secondary emphasis: `500`
- Section titles and button emphasis: `600`
- Use `700` sparingly

## Layout tokens

```css
:root {
  --container-sm: 40rem;
  --container-md: 48rem;
  --container-lg: 64rem;
  --container-xl: 72rem;

  --control-height-sm: 2rem;
  --control-height-md: 2.5rem;
  --control-height-lg: 3rem;

  --sidebar-width: 16rem;
  --header-height: 3.5rem;
}
```

### Layout guidance

- Standard forms and controls should usually use `control-height-md`.
- Larger CTAs or hero inputs can use `control-height-lg`.
- Keep content width disciplined; many dashboards look better at `container-lg` than full width.
- Use stable container widths across pages to reduce visual drift.

## Border guidance

```css
:root {
  --border-width: 1px;
  --border-width-strong: 1.5px;
}
```

- Default to `1px`
- Use stronger borders only for focus, drag states, or high-emphasis grouping

## Z-index guidance

```css
:root {
  --z-base: 0;
  --z-dropdown: 20;
  --z-sticky: 30;
  --z-overlay: 40;
  --z-modal: 50;
  --z-toast: 60;
}
```

Keep layering predictable. Do not invent arbitrary large values unless integration constraints force it.

## Token usage checklist

Before shipping, verify:

- Are most spacing choices coming from the shared spacing scale?
- Are radii limited to a small family of values?
- Are shadows rare and purposeful?
- Are typography steps consistent across sections?
- Do containers and control heights align into a stable system?
