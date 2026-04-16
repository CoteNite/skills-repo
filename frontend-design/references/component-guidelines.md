# Component Guidelines Reference

Use this reference when the task needs practical component-level decisions for a minimal, shadcn-inspired product UI. These rules are intentionally conservative: the interface should feel calm, systematic, and polished in both light and dark mode.

## Global component principles

- Every component should inherit the same token system for color, radius, spacing, border, and focus.
- Prefer subtle separation over loud decoration.
- Strong interaction feedback matters more than ornamental styling.
- Keep visual density controlled: do not over-pad everything, but do not let components collapse into cramped layouts.
- If a component is interactive, its hover, focus, disabled, and active states must be obvious.

## Buttons

### Primary button
Use for the single most important action in a local area.

- Filled using `primary` / `primary-foreground`
- Strong contrast
- Medium radius
- Minimal shadow or none by default
- Hover should slightly shift tone, not become flashy
- Press state can use a tiny scale-down

### Secondary button
Use for supporting actions.

- Filled with `secondary`
- Text uses `secondary-foreground`
- Keep visually quieter than primary

### Outline button
Use where surface preservation matters.

- Transparent or `background`
- Border uses `border`
- Hover may shift to `accent`

### Ghost button
Use for low-emphasis actions in toolbars, lists, and tables.

- No heavy border by default
- Hover uses `accent`
- Avoid using ghost buttons for destructive primary actions

### Button rules

- Keep heights consistent across the system.
- Prefer icon spacing of `0.5rem`.
- Do not mix multiple radii styles across button variants.
- Disabled buttons should reduce contrast and block pointer affordance.
- Focus ring should remain visible on all button types.

## Inputs and forms

### Text inputs

- Use `background` or a soft `card` surface
- Border should be calm and structural
- Placeholder text should be muted, never close to foreground contrast
- Focus state should rely on border + `ring`, not dramatic glow
- Input heights should align with button heights

### Textareas

- Same visual language as inputs
- Generous line height
- Resize behavior should be intentional; do not leave browser defaults if they conflict with the system

### Selects and comboboxes

- Treat trigger as an input-like control
- Menu surface should use `popover`
- Selected option should use `accent` or subtle primary emphasis

### Labels and help text

- Labels should be concise and readable
- Helper text should use `muted-foreground`
- Error text can use `destructive`, but do not turn the whole form red unless necessary

### Form rules

- Use spacing to group related fields before adding separators.
- One column by default; expand to multi-column only when content clearly benefits.
- Required indicators should be subtle but discoverable.

## Cards

Use cards to group information, not as decoration.

- Background uses `card`
- Border preferred over heavy shadow
- Radius should match the system default
- Padding should be consistent across card families
- Use a small increase in elevation only for interactive cards
- Titles, metadata, and actions should align on a stable grid

### Clickable cards

- Add hover feedback only if the whole card is interactive
- Prefer slight border or background shift plus tiny lift
- Keep hit area generous

## Dialogs and drawers

### Dialog

- Use for focused tasks and confirmations
- Surface should clearly separate from page background
- Width should be disciplined; do not make dialogs full-screen unless the task requires it
- Header, body, and footer should have predictable spacing
- Backdrop should dim, not overpower

### Drawer / sheet

- Use when progressive context is helpful
- Motion should be clean and short
- Maintain clear internal sections and sticky actions only when helpful

## Dropdowns, popovers, and menus

- Use `popover` surface and `popover-foreground`
- Keep menu item height compact but clickable
- Hover/active states should use `accent`
- Add separators sparingly
- Shadows should remain soft and controlled

## Navigation bars

### Top navigation

- Keep height compact and stable
- Use strong alignment and predictable spacing
- Brand area, nav links, search, and actions should each have a clear zone
- Avoid oversized shadows or glossy effects

### Side navigation

- Use subtle sectional grouping
- Active item should use a restrained highlight, not a loud pill unless the product tone calls for it
- Collapsed state should still preserve icon clarity and tooltip access

## Tables and data lists

- Prioritize readability over decorative chrome
- Use subtle row separators or light zebra tint, not both aggressively
- Numeric columns should align clearly
- Actions should remain discoverable but not clutter every row
- Selected and hover states should be distinct but restrained

## Tabs

- Use tabs for lateral navigation between related views
- Active state should be clear through text contrast and a precise indicator
- Avoid large animated pills unless the product tone explicitly asks for it

## Badges and status chips

- Keep them compact and semantic
- Prefer muted or softly tinted backgrounds
- Do not overuse saturated chips in dense admin interfaces

## Empty states

- Keep illustration optional and restrained
- One clear headline, short explanation, one primary action
- Avoid overly cheerful marketing tone in serious product areas

## Toasts and inline notices

- Use elevation sparingly
- Color should communicate type without turning the entire UI colorful
- Keep copy concise and actionable

## Component consistency checklist

Before finalizing a UI, verify:

- Are component heights and radii consistent?
- Are border and shadow treatments coming from the same system?
- Do hover and focus states feel related across components?
- Is the primary action visually obvious without overwhelming the page?
- Do light and dark mode preserve the same component hierarchy?
