# Minimal Theme Tokens Reference

Use this reference when the task needs a dependable, minimal, shadcn-inspired visual system. These tokens are designed for product UIs that need both light and dark themes, strong readability, restrained accent usage, and clean semantic roles.

## Principles

- Stay neutral-first. Most of the interface should be carried by surface contrast, spacing, and typography rather than loud color.
- Keep the accent color intentional. It should guide action, focus, and selection rather than decorate every surface.
- Reuse semantic tokens consistently instead of introducing one-off hex values per component.
- Keep light and dark mode structurally equivalent: the same roles should exist in both themes.
- Prefer soft contrast transitions over stark black/white extremes, while preserving accessibility.

## Recommended semantic token set

Use these token names whenever possible:

- `background`
- `foreground`
- `card`
- `card-foreground`
- `popover`
- `popover-foreground`
- `primary`
- `primary-foreground`
- `secondary`
- `secondary-foreground`
- `muted`
- `muted-foreground`
- `accent`
- `accent-foreground`
- `destructive`
- `destructive-foreground`
- `border`
- `input`
- `ring`

### Optional extended semantic tokens

Add these only when the product genuinely needs them. Keep them semantic and system-wide.

- `warning`
- `warning-foreground`
- `success`
- `success-foreground`
- `info`
- `info-foreground`
- `placeholder`
- `link`
- `link-visited`
- `shadow-xs`
- `shadow-sm`
- `shadow-md`
- `shadow-lg`
- `shadow-xl`

## Default minimal palette

This palette follows a shadcn-like neutral philosophy: balanced neutrals, low-noise surfaces, and one restrained dark accent.

### Light mode

```css
:root {
  --background: 0 0% 100%;
  --foreground: 222.2 47.4% 11.2%;

  --card: 0 0% 100%;
  --card-foreground: 222.2 47.4% 11.2%;

  --popover: 0 0% 100%;
  --popover-foreground: 222.2 47.4% 11.2%;

  --primary: 222.2 47.4% 11.2%;
  --primary-foreground: 210 40% 98%;

  --secondary: 210 40% 96.1%;
  --secondary-foreground: 222.2 47.4% 11.2%;

  --muted: 210 40% 96.1%;
  --muted-foreground: 215.4 16.3% 46.9%;

  --accent: 210 40% 96.1%;
  --accent-foreground: 222.2 47.4% 11.2%;

  --destructive: 0 84.2% 60.2%;
  --destructive-foreground: 210 40% 98%;

  --border: 214.3 31.8% 91.4%;
  --input: 214.3 31.8% 91.4%;
  --ring: 222.2 84% 4.9%;

  --radius: 0.75rem;
}
```

### Dark mode

```css
.dark {
  --background: 222.2 84% 4.9%;
  --foreground: 210 40% 98%;

  --card: 222.2 84% 6.2%;
  --card-foreground: 210 40% 98%;

  --popover: 222.2 84% 6.2%;
  --popover-foreground: 210 40% 98%;

  --primary: 210 40% 98%;
  --primary-foreground: 222.2 47.4% 11.2%;

  --secondary: 217.2 32.6% 17.5%;
  --secondary-foreground: 210 40% 98%;

  --muted: 217.2 32.6% 17.5%;
  --muted-foreground: 215 20.2% 65.1%;

  --accent: 217.2 32.6% 17.5%;
  --accent-foreground: 210 40% 98%;

  --destructive: 0 62.8% 30.6%;
  --destructive-foreground: 210 40% 98%;

  --border: 217.2 32.6% 17.5%;
  --input: 217.2 32.6% 17.5%;
  --ring: 212.7 26.8% 83.9%;
}
```

## Optional status and utility tokens

If the interface includes alerts, health states, or data visualization, this restrained extension is appropriate.

### Light mode additions

```css
:root {
  --warning: 38 92% 50%;
  --warning-foreground: 222.2 47.4% 11.2%;

  --success: 142 71% 45%;
  --success-foreground: 210 40% 98%;

  --info: 217 91% 60%;
  --info-foreground: 210 40% 98%;

  --placeholder: 215.4 16.3% 65%;
  --link: 222.2 47.4% 11.2%;
  --link-visited: 215.4 16.3% 46.9%;

  --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.08), 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 8px 24px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 16px 40px rgba(15, 23, 42, 0.12);
  --shadow-xl: 0 20px 48px rgba(15, 23, 42, 0.14);
}
```

### Dark mode additions

```css
.dark {
  --warning: 43 96% 56%;
  --warning-foreground: 222.2 47.4% 11.2%;

  --success: 142 71% 58%;
  --success-foreground: 222.2 47.4% 11.2%;

  --info: 217 91% 70%;
  --info-foreground: 222.2 47.4% 11.2%;

  --placeholder: 215 20.2% 50%;
  --link: 210 40% 98%;
  --link-visited: 215 20.2% 65.1%;

  --shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.22);
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.32), 0 1px 2px rgba(0, 0, 0, 0.2);
  --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.32);
  --shadow-lg: 0 16px 40px rgba(0, 0, 0, 0.4);
  --shadow-xl: 0 20px 48px rgba(0, 0, 0, 0.46);
}
```

## Usage guidance by role

- `background`: page canvas; keep calm and unobtrusive.
- `foreground`: default text color; always optimize for readability first.
- `card` / `popover`: slightly separated surfaces for grouped content and floating layers.
- `primary`: strongest interactive emphasis; use for primary CTA, selected states, and key active indicators.
- `secondary`: low-emphasis filled surfaces.
- `muted`: subdued surfaces, tags, helper zones, skeleton backgrounds, or section bands.
- `accent`: hover and highlight surface; keep close to the neutral family in minimal mode.
- `destructive`: delete, danger, irreversible actions only.
- `border` / `input`: quiet structure; they should organize the interface without dominating it.
- `ring`: keyboard focus and accessible active outlines.

## Minimal styling rules

- Prefer background differences before adding strong shadows.
- Prefer border + tonal separation before large glow effects.
- Keep destructive red isolated to destructive actions.
- Use warning, success, and info colors mainly for feedback, badges, status chips, inline alerts, and charts that truly need semantic state.
- Do not use semantic feedback colors as decorative brand accents.
- Do not use the accent color as a large background fill across the page.
- Link color should remain readable and restrained; prefer underline or weight change for emphasis instead of loud hue shifts.
- Placeholder text should stay visibly secondary while remaining readable.
- Avoid mixing blue-gray, warm-gray, and zinc-gray systems in one product. Pick one neutral family and stay consistent.

## Optional neutral family choices

Choose one family and use it consistently across the app:

- `zinc`: slightly modern and balanced
- `slate`: cooler, more technical
- `stone`: warmer and softer
- `gray`: generic fallback when the project already uses it

For default product work, prefer `zinc` or `slate`.
