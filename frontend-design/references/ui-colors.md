# UI Color System Reference

Reference color palettes for minimalist UI design with dual (light/dark) mode support. Inspired by shadcn/ui and Material Design 3.

---

## Design Principles

1. **Minimalism First**: Use neutral base colors with strategic accent usage
2. **High Contrast**: Ensure WCAG AA compliance in both modes
3. **Semantic Clarity**: Colors carry meaning, not just decoration
4. **Consistent Shadows**: Elevation through shadow, not just color

---

## Light Mode Palette

### Neutral Scale (Background & Text)

| Token | Hex | Usage |
|-------|-----|-------|
| `--background` | `#FFFFFF` | Page background |
| `--foreground` | `#0A0A0A` | Primary text |
| `--card` | `#FFFFFF` | Card surfaces |
| `--card-foreground` | `#0A0A0A` | Card text |
| `--popover` | `#FFFFFF` | Dropdown/menu backgrounds |
| `--popover-foreground` | `#0A0A0A` | Dropdown/menu text |
| `--muted` | `#F5F5F5` | Secondary backgrounds |
| `--muted-foreground` | `#737373` | Secondary text |
| `--border` | `#E5E5E5` | Borders and dividers |
| `--input` | `#E5E5E5` | Input backgrounds |
| `--placeholder` | `#A3A3A3` | Placeholder text |

### Primary Colors

| Token | Hex | Usage |
|-------|-----|-------|
| `--primary` | `#0A0A0A` | Primary actions, key UI elements |
| `--primary-foreground` | `#FFFFFF` | Text on primary |
| `--secondary` | `#F5F5F5` | Secondary actions |
| `--secondary-foreground` | `#0A0A0A` | Text on secondary |

### Accent & Interactive States

| Token | Hex | Usage |
|-------|-----|-------|
| `--accent` | `#F5F5F5` | Hover states, highlights |
| `--accent-foreground` | `#0A0A0A` | Text on accent |
| `--link` | `#0A0A0A` | Links (underline on hover) |
| `--link-visited` | `#737373` | Visited links |

### Feedback Colors

| Token | Hex | Usage |
|-------|-----|-------|
| `--destructive` | `#EF4444` | Destructive actions |
| `--destructive-foreground` | `#FFFFFF` | Text on destructive |
| `--warning` | `#F59E0B` | Warning states |
| `--warning-foreground` | `#0A0A0A` | Text on warning |
| `--success` | `#22C55E` | Success states |
| `--success-foreground` | `#FFFFFF` | Text on success |
| `--info` | `#3B82F6` | Informational |
| `--info-foreground` | `#FFFFFF` | Text on info |

### Shadows (Light Mode)

| Token | Value | Usage |
|-------|-------|-------|
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.05)` | Subtle elevation |
| `--shadow` | `0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06)` | Card elevation |
| `--shadow-md` | `0 4px 6px rgba(0,0,0,0.1), 0 2px 4px rgba(0,0,0,0.06)` | Modal elevation |
| `--shadow-lg` | `0 10px 15px rgba(0,0,0,0.1), 0 4px 6px rgba(0,0,0,0.05)` | Dropdown elevation |
| `--shadow-xl` | `0 20px 25px rgba(0,0,0,0.1), 0 10px 10px rgba(0,0,0,0.04)` | Toast elevation |

### Border Radius

| Token | Value | Usage |
|-------|-------|-------|
| `--radius-sm` | `0.375rem` | Small elements (inputs, badges) |
| `--radius` | `0.5rem` | Default elements (buttons, cards) |
| `--radius-md` | `0.625rem` | Medium components |
| `--radius-lg` | `0.75rem` | Large components (modals) |
| `--radius-xl` | `1rem` | Extra large (special containers) |
| `--radius-full` | `9999px` | Pills, avatars |

---

## Dark Mode Palette

### Neutral Scale (Background & Text)

| Token | Hex | Usage |
|-------|-----|-------|
| `--background` | `#0A0A0A` | Page background |
| `--foreground` | `#FAFAFA` | Primary text |
| `--card` | `#171717` | Card surfaces |
| `--card-foreground` | `#FAFAFA` | Card text |
| `--popover` | `#171717` | Dropdown/menu backgrounds |
| `--popover-foreground` | `#FAFAFA` | Dropdown/menu text |
| `--muted` | `#262626` | Secondary backgrounds |
| `--muted-foreground` | `#A3A3A3` | Secondary text |
| `--border` | `#262626` | Borders and dividers |
| `--input` | `#262626` | Input backgrounds |
| `--placeholder` | `#737373` | Placeholder text |

### Primary Colors

| Token | Hex | Usage |
|-------|-----|-------|
| `--primary` | `#FAFAFA` | Primary actions, key UI elements |
| `--primary-foreground` | `#0A0A0A` | Text on primary |
| `--secondary` | `#262626` | Secondary actions |
| `--secondary-foreground` | `#FAFAFA` | Text on secondary |

### Accent & Interactive States

| Token | Hex | Usage |
|-------|-----|-------|
| `--accent` | `#262626` | Hover states, highlights |
| `--accent-foreground` | `#FAFAFA` | Text on accent |
| `--link` | `#FAFAFA` | Links (underline on hover) |
| `--link-visited` | `#A3A3A3` | Visited links |

### Feedback Colors

| Token | Hex | Usage |
|-------|-----|-------|
| `--destructive` | `#EF4444` | Destructive actions |
| `--destructive-foreground` | `#FFFFFF` | Text on destructive |
| `--warning` | `#FBBF24` | Warning states |
| `--warning-foreground` | `#0A0A0A` | Text on warning |
| `--success` | `#4ADE80` | Success states |
| `--success-foreground` | `#0A0A0A` | Text on success |
| `--info` | `#60A5FA` | Informational |
| `--info-foreground` | `#0A0A0A` | Text on info |

### Shadows (Dark Mode)

| Token | Value | Usage |
|-------|-------|-------|
| `--shadow-sm` | `0 1px 2px rgba(0,0,0,0.3)` | Subtle elevation |
| `--shadow` | `0 1px 3px rgba(0,0,0,0.4), 0 1px 2px rgba(0,0,0,0.3)` | Card elevation |
| `--shadow-md` | `0 4px 6px rgba(0,0,0,0.4), 0 2px 4px rgba(0,0,0,0.3)` | Modal elevation |
| `--shadow-lg` | `0 10px 15px rgba(0,0,0,0.4), 0 4px 6px rgba(0,0,0,0.2)` | Dropdown elevation |
| `--shadow-xl` | `0 20px 25px rgba(0,0,0,0.4), 0 10px 10px rgba(0,0,0,0.2)` | Toast elevation |

---

## Dual Mode Implementation

### CSS Custom Properties Approach

```css
:root {
  --background: #FFFFFF;
  --foreground: #0A0A0A;
  --card: #FFFFFF;
  --card-foreground: #0A0A0A;
  --muted: #F5F5F5;
  --muted-foreground: #737373;
  --border: #E5E5E5;
  --input: #E5E5E5;
  --primary: #0A0A0A;
  --primary-foreground: #FFFFFF;
  --secondary: #F5F5F5;
  --secondary-foreground: #0A0A0A;
  --accent: #F5F5F5;
  --accent-foreground: #0A0A0A;
  --destructive: #EF4444;
  --destructive-foreground: #FFFFFF;
  --warning: #F59E0B;
  --warning-foreground: #0A0A0A;
  --success: #22C55E;
  --success-foreground: #FFFFFF;
  --info: #3B82F6;
  --info-foreground: #FFFFFF;
  --radius: 0.5rem;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.05);
  --shadow: 0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06);
  --shadow-md: 0 4px 6px rgba(0,0,0,0.1), 0 2px 4px rgba(0,0,0,0.06);
  --shadow-lg: 0 10px 15px rgba(0,0,0,0.1), 0 4px 6px rgba(0,0,0,0.05);
  --shadow-xl: 0 20px 25px rgba(0,0,0,0.1), 0 10px 10px rgba(0,0,0,0.04);
}

.dark {
  --background: #0A0A0A;
  --foreground: #FAFAFA;
  --card: #171717;
  --card-foreground: #FAFAFA;
  --muted: #262626;
  --muted-foreground: #A3A3A3;
  --border: #262626;
  --input: #262626;
  --primary: #FAFAFA;
  --primary-foreground: #0A0A0A;
  --secondary: #262626;
  --secondary-foreground: #FAFAFA;
  --accent: #262626;
  --accent-foreground: #FAFAFA;
  --destructive: #EF4444;
  --destructive-foreground: #FFFFFF;
  --warning: #FBBF24;
  --warning-foreground: #0A0A0A;
  --success: #4ADE80;
  --success-foreground: #0A0A0A;
  --info: #60A5FA;
  --info-foreground: #0A0A0A;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.3);
  --shadow: 0 1px 3px rgba(0,0,0,0.4), 0 1px 2px rgba(0,0,0,0.3);
  --shadow-md: 0 4px 6px rgba(0,0,0,0.4), 0 2px 4px rgba(0,0,0,0.3);
  --shadow-lg: 0 10px 15px rgba(0,0,0,0.4), 0 4px 6px rgba(0,0,0,0.2);
  --shadow-xl: 0 20px 25px rgba(0,0,0,0.4), 0 10px 10px rgba(0,0,0,0.2);
}
```

### Tailwind CSS Config

```js
// tailwind.config.js
const config = {
  darkMode: ["class"],
  theme: {
    container: {
      center: true,
      padding: "2rem",
      screens: {
        "2xl": "1400px",
      },
    },
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
    },
  },
};
```

### HSL CSS Variable Definition

```css
:root {
  --background: 0 0% 100%;
  --foreground: 0 0% 4%;
  --card: 0 0% 100%;
  --card-foreground: 0 0% 4%;
  --popover: 0 0% 100%;
  --popover-foreground: 0 0% 4%;
  --primary: 0 0% 4%;
  --primary-foreground: 0 0% 100%;
  --secondary: 0 0% 96%;
  --secondary-foreground: 0 0% 4%;
  --muted: 0 0% 96%;
  --muted-foreground: 0 0% 45%;
  --accent: 0 0% 96%;
  --accent-foreground: 0 0% 4%;
  --destructive: 0 84% 60%;
  --destructive-foreground: 0 0% 100%;
  --warning: 38 92% 50%;
  --warning-foreground: 0 0% 4%;
  --success: 142 71% 45%;
  --success-foreground: 0 0% 100%;
  --info: 217 91% 60%;
  --info-foreground: 0 0% 100%;
  --border: 0 0% 90%;
  --input: 0 0% 90%;
  --ring: 0 0% 4%;
  --radius: 0.5rem;
}

.dark {
  --background: 0 0% 4%;
  --foreground: 0 0% 98%;
  --card: 0 0% 9%;
  --card-foreground: 0 0% 98%;
  --popover: 0 0% 9%;
  --popover-foreground: 0 0% 98%;
  --primary: 0 0% 98%;
  --primary-foreground: 0 0% 4%;
  --secondary: 0 0% 15%;
  --secondary-foreground: 0 0% 98%;
  --muted: 0 0% 15%;
  --muted-foreground: 0 0% 64%;
  --accent: 0 0% 15%;
  --accent-foreground: 0 0% 98%;
  --destructive: 0 84% 60%;
  --destructive-foreground: 0 0% 100%;
  --warning: 43 96% 56%;
  --warning-foreground: 0 0% 4%;
  --success: 142 71% 58%;
  --success-foreground: 0 0% 4%;
  --info: 217 91% 70%;
  --info-foreground: 0 0% 4%;
  --border: 0 0% 15%;
  --input: 0 0% 15%;
  --ring: 0 0% 98%;
}
```

---

## Typography System

### Font Stack

| Purpose | Font Family |
|---------|-------------|
| Display | `Inter`, system-ui, sans-serif |
| Body | `Inter`, system-ui, sans-serif |
| Mono | `JetBrains Mono`, `Fira Code`, monospace |

### Type Scale (Material Design 3)

| Style | Size | Weight | Line Height | Usage |
|-------|------|--------|-------------|-------|
| Display Large | 57px | 400 | 64px | Hero text |
| Display Medium | 45px | 400 | 52px | Large headers |
| Display Small | 36px | 400 | 44px | Section headers |
| Headline Large | 32px | 400 | 40px | Page titles |
| Headline Medium | 28px | 400 | 36px | Section titles |
| Headline Small | 24px | 400 | 32px | Card titles |
| Title Large | 22px | 500 | 28px | Modal titles |
| Title Medium | 16px | 500 | 24px | Button text |
| Title Small | 14px | 500 | 20px | Tab text |
| Body Large | 16px | 400 | 24px | Primary content |
| Body Medium | 14px | 400 | 20px | Secondary content |
| Body Small | 12px | 400 | 16px | Captions |
| Label Large | 14px | 500 | 20px | Form labels |
| Label Medium | 12px | 500 | 16px | Small buttons |
| Label Small | 11px | 500 | 16px | Badges |

---

## Spacing System

### Base Unit: 4px

| Token | Value | Pixels |
|-------|-------|--------|
| `--space-0` | 0 | 0px |
| `--space-1` | 0.25rem | 4px |
| `--space-2` | 0.5rem | 8px |
| `--space-3` | 0.75rem | 12px |
| `--space-4` | 1rem | 16px |
| `--space-5` | 1.25rem | 20px |
| `--space-6` | 1.5rem | 24px |
| `--space-8` | 2rem | 32px |
| `--space-10` | 2.5rem | 40px |
| `--space-12` | 3rem | 48px |
| `--space-16` | 4rem | 64px |
| `--space-20` | 5rem | 80px |
| `--space-24` | 6rem | 96px |

---

## Component Patterns

### Button Variants

| Variant | Light Mode | Dark Mode | Usage |
|---------|-----------|-----------|-------|
| Primary | Black bg, white text | White bg, black text | Main CTA |
| Secondary | Gray bg, black text | Dark gray bg, white text | Secondary actions |
| Ghost | Transparent, hover gray | Transparent, hover dark | Tertiary actions |
| Destructive | Red bg, white text | Red bg, white text | Danger actions |
| Outline | Border, transparent bg | Border, transparent bg | Alternative style |
| Link | Underline on hover | Underline on hover | Inline navigation |

### Input States

| State | Light Mode | Dark Mode |
|-------|-----------|-----------|
| Default | Gray border, white bg | Dark border, dark bg |
| Hover | Darker border | Lighter border |
| Focus | Black ring (2px) | White ring (2px) |
| Disabled | 50% opacity | 50% opacity |
| Error | Red border, light red bg | Red border, dark red bg |

---

## Accessibility Checklist

- [ ] Color contrast ratio ≥ 4.5:1 for normal text
- [ ] Color contrast ratio ≥ 3:1 for large text and UI components
- [ ] Focus indicators visible in both modes
- [ ] No color-only information (icons/text provide context)
- [ ] Dark mode doesn't cause luminance issues (pure black avoided)
- [ ] Interactive elements have minimum 44x44px touch target

---

## Example: Complete Theme Toggle Component

```tsx
"use client";

import { useEffect, useState } from "react";

export function ThemeToggle() {
  const [theme, setTheme] = useState<"light" | "dark">("light");

  useEffect(() => {
    const stored = localStorage.getItem("theme");
    if (stored === "dark" || (!stored && window.matchMedia("(prefers-color-scheme: dark)").matches)) {
      setTheme("dark");
      document.documentElement.classList.add("dark");
    }
  }, []);

  const toggle = () => {
    const next = theme === "light" ? "dark" : "light";
    setTheme(next);
    document.documentElement.classList.toggle("dark");
    localStorage.setItem("theme", next);
  };

  return (
    <button
      onClick={toggle}
      className="p-2 rounded-lg bg-secondary hover:bg-accent transition-colors"
      aria-label="Toggle theme"
    >
      {theme === "light" ? "🌙" : "☀️"}
    </button>
  );
}
```
