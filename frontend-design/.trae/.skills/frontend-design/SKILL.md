---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples include websites, landing pages, dashboards, React components, HTML/CSS layouts, or when styling/beautifying any web UI). Generates creative, polished code and UI design that avoids generic AI aesthetics. 
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

## Design Thinking

Before coding, understand the context and commit to a BOLD aesthetic direction:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.

Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
- Production-grade and functional
- Visually striking and memorable
- Cohesive with a clear aesthetic point-of-view
- Meticulously refined in every detail

## Frontend Aesthetics Guidelines

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.

NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.

## Minimalist Dual-Mode UI System

**IMPORTANT**: When the user explicitly requests minimalist/simplistic UI, black & white themes, dual light/dark mode support, shadcn/ui style, or Material Design, you MUST use the comprehensive color system defined in `references/ui-colors.md`.

### When to Use This System

This dual-mode minimalist system is REQUIRED when:
- User says: minimalist, simplistic, minimal UI, clean design
- User says: black and white, monochrome, single color accent
- User says: light and dark mode, dark mode, dual theme
- User says: shadcn/ui, Radix UI, Material Design
- User says: professional, corporate, enterprise UI
- Context implies: dashboard, admin panel, settings page, data display

### Core Principles

1. **Minimal Color Usage**: Use neutral black/white with ONE accent color maximum
2. **Elevation Through Shadow**: Differentiate layers via shadow, not color
3. **Semantic Colors Only**: Red/green/yellow ONLY for feedback states
4. **Full Accessibility**: Both modes must pass WCAG AA contrast
5. **CSS Variable Architecture**: All colors via CSS custom properties for theme switching

### Implementation Pattern

```css
/* REQUIRED: Base light theme */
:root {
  --background: #FFFFFF;
  --foreground: #0A0A0A;
  --card: #FFFFFF;
  --muted: #F5F5F5;
  --border: #E5E5E5;
  --primary: #0A0A0A;
  --primary-foreground: #FFFFFF;
  --radius: 0.5rem;
  --shadow: 0 1px 3px rgba(0,0,0,0.1);
}

/* REQUIRED: Dark mode via .dark class */
.dark {
  --background: #0A0A0A;
  --foreground: #FAFAFA;
  --card: #171717;
  --muted: #262626;
  --border: #262626;
  --primary: #FAFAFA;
  --primary-foreground: #0A0A0A;
  --shadow: 0 1px 3px rgba(0,0,0,0.4);
}

/* REQUIRED: Theme toggle logic */
<script>
const toggleTheme = () => {
  document.documentElement.classList.toggle('dark');
  localStorage.setItem('theme', document.documentElement.classList.contains('dark') ? 'dark' : 'light');
};
</script>
```

### Material Design 3 Typography Scale

Use this type scale for refined minimalism:

| Style | Size | Weight | Usage |
|-------|------|--------|-------|
| Display | 36-57px | 400 | Hero text |
| Headline | 24-32px | 400 | Page titles |
| Title | 16-22px | 500 | Section headers, buttons |
| Body | 14-16px | 400 | Primary content |
| Label | 11-14px | 500 | Badges, tabs, small labels |

### Component Constraints

| Component | Light Mode | Dark Mode | Rule |
|-----------|-----------|-----------|------|
| Button Primary | Black bg, white text | White bg, black text | Main CTA |
| Button Secondary | Gray bg, black text | Dark gray bg, white text | Secondary actions |
| Input | Gray border, white bg | Dark border, dark bg | Focus ring required |
| Card | White bg, subtle shadow | Dark bg, subtle shadow | Elevation NOT color |
| Border | #E5E5E5 | #262626 | Subtle, not harsh |

### Verification Checklist

Before delivering minimalist/dual-mode UI, verify:
- [ ] CSS variables used for ALL colors (no hardcoded hex in components)
- [ ] `.dark` class toggles all color variables correctly
- [ ] Shadow works in both modes
- [ ] Focus indicators visible in both modes
- [ ] Touch targets ≥ 44x44px
- [ ] Contrast ratio ≥ 4.5:1 for normal text

## Reference Documentation

- [UI Colors Reference](references/ui-colors.md) - Complete dual-mode color system, typography, spacing
