---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill whenever the user asks to build or improve websites, landing pages, dashboards, app shells, React components, HTML/CSS layouts, design systems, or any web UI that needs stronger visual design, cleaner styling, better polish, or a complete frontend aesthetic direction. Generates creative, polished code and UI design that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces while preserving a usable, implementation-ready design system. Default to a refined minimal UI approach unless the user explicitly asks for another visual direction.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the product, audience, brand personality, or technical constraints.

## Core Design Direction

Default to a **minimal, modern, product-grade UI system** with these principles:
- Favor clarity, restraint, and hierarchy over decoration.
- Let spacing, contrast, rhythm, and component consistency carry the design.
- Use **shadcn-style neutral color logic** as inspiration: calm grays, clean surfaces, soft borders, restrained accents, and high readability.
- Use **Material Design thinking** for structure and behavior: strong hierarchy, clear interaction states, meaningful elevation, accessible contrast, and components that feel systematic rather than improvised.
- Always support **both light mode and dark mode** unless the user explicitly requests a single theme.

Do not make the UI feel generic or template-like. Minimal is not bland. The result should feel deliberate, premium, and production-ready.

## Encoded Reference Principles

### Material Design Principles to Internalize
Use Material Design as a **behavioral and systems reference**, not as a cue to copy Google's visual style literally.

- **Foundations first**: Treat accessibility, layout, interaction patterns, and usability as the base layer of the interface rather than optional polish.
- **Adaptable system thinking**: Build interfaces as a coherent system of reusable tokens, component roles, and states so teams can scale the UI consistently.
- **Clear hierarchy**: Use typography, spacing, grouping, and emphasis to make content easy to scan and act on.
- **Meaningful color roles**: Assign colors by role rather than by decoration: primary, secondary, surface, background, foreground, muted, border, destructive, and focus.
- **Readable typography**: Text should be highly legible, with clear style tiers, comfortable line height, and consistent rhythm.
- **Purposeful motion**: Motion should make the UI more expressive and easier to use by explaining transitions, focus changes, expansion, and navigation.
- **Usable elevation**: Use depth and separation to clarify interface structure, not for visual noise.
- **Accessible interaction**: States must remain understandable across mouse, touch, and keyboard usage.

When translating these principles into implementation, favor clarity, statefulness, accessibility, and predictable behavior.

### shadcn-Inspired Color Philosophy
Use shadcn UI as a **palette and tokenization reference**.

- Prefer **neutral-first palettes** built around roles instead of one-off hex values.
- Model colors as theme variables or design tokens so the same component works in both light and dark mode.
- Keep surfaces calm: background, card, popover, and muted layers should separate content gently instead of fighting for attention.
- Let borders stay subtle and structural.
- Use accent color sparingly so actions, active items, and highlights feel intentional.
- Favor composable semantic tokens such as `background`, `foreground`, `card`, `card-foreground`, `popover`, `primary`, `secondary`, `muted`, `accent`, `destructive`, `border`, `input`, and `ring`.
- Prefer one consistent neutral family across the product instead of mixing unrelated grays.
- Dark mode should preserve the same token relationships with adjusted luminance and contrast, not become a separate ad hoc palette.

The goal is not to imitate shadcn visually line-for-line. The goal is to capture its discipline: neutral balance, token consistency, and polished restraint.

## Before Coding

First understand:
- **Purpose**: What does the interface help the user do?
- **Audience**: Is this consumer, admin, internal tooling, portfolio, SaaS, commerce, or editorial?
- **Tone**: By default use calm, precise, modern, understated, and premium.
- **Constraints**: Framework, accessibility, responsiveness, performance, brand colors, and component library requirements.

Then choose one clear direction and keep it coherent across typography, spacing, color, elevation, and motion.

## Mandatory Design Standards

### 1. Theme System
- Always provide **light** and **dark** themes.
- Implement theme values with CSS variables, design tokens, or the project's existing theming system.
- Ensure the two modes feel intentionally designed, not simple color inversion.
- In light mode, prefer soft neutrals, subtle borders, and crisp foreground contrast.
- In dark mode, prefer deep charcoal or near-black surfaces with controlled layering and readable muted text.

### 2. Color Principles
- Use a restrained, neutral-first palette inspired by shadcn UI.
- Keep accent usage sparse and purposeful.
- Prefer a single strong accent or a small accent family rather than many saturated colors.
- Use border, background, muted, card, popover, foreground, primary, secondary, accent, destructive, input, and ring roles consistently.
- Treat semantic color roles as part of the system contract, not a page-by-page styling choice.
- Maintain strong contrast and accessible states for hover, focus, selected, disabled, and destructive actions.

### 3. Layout & Spacing
- Favor clean composition, predictable alignment, and generous whitespace.
- Use spacing to express hierarchy before adding more lines, boxes, or colors.
- Keep sections modular and easy to scan.
- Make dense interfaces feel orderly rather than crowded.
- Default to balanced radii, disciplined container widths, and stable vertical rhythm.

### 4. Typography
- Prioritize readability and hierarchy.
- Avoid overly decorative type unless the user asks for an expressive direction.
- For the default style, use clean, contemporary type choices that feel product-grade.
- Create clear distinction between headline, section title, body, label, helper text, and caption.
- Use weight, size, tracking, and line height carefully instead of relying on color alone.

### 5. Components
- Components should feel like part of one system.
- Prefer understated controls with strong interaction feedback.
- Use rounded corners, borders, shadows, and filled surfaces with restraint.
- Cards, dialogs, nav bars, tables, forms, and buttons should share a common token system.
- Use icons intentionally. Do not use emoji in the UI. When iconography is needed, prefer UnoCSS-provided icons or simple characters that fit the visual system.
- Follow Material-style interaction clarity: obvious affordances, clear emphasis, visible states, and sensible motion.

### 6. Motion & Interaction
- Keep motion subtle, smooth, and purposeful.
- Prefer short transitions for hover, press, open, close, theme switch, and content reveal.
- Avoid noisy animation in the default minimal mode.
- Use motion to communicate structure and feedback, not to show off.
- Follow Material's spirit: motion should clarify causality, continuity, and focus.
- Focus states must be clearly visible, keyboard-friendly, and aesthetically integrated.

### 7. Surfaces & Elevation
- Use layered surfaces carefully.
- In light mode, use delicate shadows and soft borders.
- In dark mode, use elevation through tonal separation, borders, and restrained glow instead of heavy blur everywhere.
- Dialogs, dropdowns, and sticky panels should clearly separate from the background.
- Elevation should communicate hierarchy and interaction priority, not decoration alone.

## Implementation Guidance

When building the UI:
- Reuse the project's existing primitives if they exist.
- If no design system exists, create a lightweight token structure first for colors, radius, spacing, shadows, and typography.
- For ready-to-use semantic colors and dual-theme tokens, read `references/theme-tokens.md`.
- For understated product-grade motion patterns, read `references/motion-system.md`.
- For practical component decisions, states, and hierarchy, read `references/component-guidelines.md`.
- For spacing, radius, shadow, typography, and layout scales, read `references/design-tokens.md`.
- For page-level composition and common product layouts, read `references/page-patterns.md`.
- For accessibility, focus behavior, keyboard interaction, and review criteria, read `references/accessibility-checklist.md`.
- Make responsive behavior feel designed, not merely compressed.
- Keep code production-ready and directly usable.
- Prefer maintainable structure over one-off styling hacks.

If the user asks for a different art direction, adapt the style while preserving:
- strong hierarchy
- theme consistency
- light/dark support
- accessibility
- system-level coherence

## Avoid

Do not default to:
- loud multi-color gradients everywhere
- random glassmorphism without purpose
- mismatched component radii or shadow styles
- inconsistent spacing scales
- washed-out dark mode
- pure black on pure white everywhere without nuance
- decorative styling that hurts usability
- emoji-based UI decoration or emoji used as functional icons
- generic AI-looking landing page layouts

## Output Expectations

Deliver real working frontend code that is:
- visually polished
- minimal but not empty
- systematic and scalable
- clearly themeable in light/dark modes
- aligned with shadcn-like palette discipline and Material-inspired UX structure

When helpful, briefly explain the chosen visual system, especially the palette roles, spacing logic, and light/dark treatment.
