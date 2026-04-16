# Page Patterns Reference

Use this reference when the task needs a full-page layout that still feels minimal, systematic, and shadcn-inspired. These patterns are designed for light and dark mode product interfaces where hierarchy, spacing, and calm composition matter more than decoration.

## Core page principles

- Start from task flow, not visual novelty.
- Each page should have one obvious primary action path.
- Use sections, spacing, and headings to create structure before adding extra borders or backgrounds.
- Keep the number of surface layers limited.
- Preserve the same hierarchy in light and dark mode.

## Standard page shell

Most product pages should follow this order:

1. Page header
2. Optional toolbar or filters
3. Primary content region
4. Secondary context panel only if clearly needed
5. Optional sticky action area for high-effort tasks

### Header guidance

A stable page header usually includes:

- Title
- Short supporting description if necessary
- Optional breadcrumb for deep information architecture
- Primary and secondary actions aligned to the right on desktop

Keep headers concise. If the page needs a paragraph to explain itself, the information architecture is probably weak.

## Dashboard pattern

Use for operational overviews, analytics, admin panels, and status monitoring.

### Structure

- Header with title, date range, or scope selector
- Top summary row with 3 to 6 key metrics
- Main insight area with charts or lists
- Supporting sections for recent activity, alerts, or breakdown tables

### Design guidance

- Metric cards should be visually quiet and easy to compare.
- Reserve accent color for selected filters, positive state emphasis, or the primary trend line.
- Avoid turning every card into a separate visual style.
- Keep chart containers consistent in padding and header structure.
- Let whitespace separate sections before using strong dividers.

### Dashboard anti-patterns

- Too many card styles in one view
- Overusing colored badges on every row
- Putting shadows on every panel
- Making KPI numbers oversized without clear hierarchy

## CRUD / data management page pattern

Use for tables, records, inventory, users, orders, and operational lists.

### Structure

- Header with title and primary action like “New item”
- Filter/search toolbar
- Table or list view
- Optional detail preview panel or drawer
- Pagination or infinite loading controls

### Design guidance

- Search and filters should feel related, not scattered.
- Primary action should sit near the table context, not float randomly.
- Bulk actions should appear only when rows are selected.
- Keep columns readable and resist squeezing too much into one table.
- Empty states should guide the next action clearly.

## Settings page pattern

Use for preferences, account settings, permissions, billing, integrations, or team configuration.

### Structure

- Page header
- Section list or left navigation when there are many categories
- Stacked settings groups with titles and helper text
- Optional sticky save bar only for long forms or risky edits

### Design guidance

- Use grouped cards or section blocks sparingly.
- Separate categories by spacing and headings more than by heavy borders.
- Destructive actions should be isolated from ordinary settings.
- Toggle, select, and input controls should align to a stable grid.
- Helper text should be readable but visually secondary.

## Auth page pattern

Use for sign in, sign up, password reset, verification, and invitation flows.

### Structure

- Centered or slightly offset form container
- Clear title and one-sentence description
- Minimal number of fields per step
- Support links below the primary action

### Design guidance

- Keep the layout sparse and focused.
- Use a single strong CTA.
- Social auth buttons should match the visual system instead of looking pasted in.
- Error messages should appear close to the field or action that caused them.
- Avoid heavy marketing visuals inside utilitarian auth flows unless the brand explicitly calls for it.

## Detail page pattern

Use for profile pages, item details, document views, and entity summaries.

### Structure

- Header with title, metadata, and actions
- Main content column
- Optional side panel for properties, status, or related actions
- Subsections arranged by importance

### Design guidance

- Keep metadata compact and scannable.
- If there is a side panel, it should support the main task rather than compete with it.
- Use section anchors or tabs only when the page is genuinely long.

## Marketing / hero page pattern

Use for landing pages, product announcements, and brand-forward public pages.

### Structure

- Hero section with headline, short description, and CTA group
- Visual or product preview
- Trust or feature section
- Supporting content blocks
- Final CTA

### Design guidance

- Even in marketing pages, stay minimal by limiting color and effect density.
- Use one visual idea consistently instead of multiple unrelated flourishes.
- CTA hierarchy should be obvious within three seconds.
- Use larger typography and whitespace, not visual clutter, to create impact.

## Form-heavy page pattern

Use for onboarding, application flows, checkout-like steps, and long setup tasks.

### Structure

- Header with title and progress if multi-step
- Group related fields into meaningful sections
- Inline validation and helper text
- Footer action row with cancel/back and primary continue/save

### Design guidance

- Reduce decision fatigue by revealing only necessary information.
- Use progressive disclosure for advanced options.
- Keep labels, controls, and errors aligned consistently.
- Avoid unnecessary visual containers around every field.

## Split-view pattern

Use when users must compare list context and detail context at the same time.

### Structure

- Left: list, navigation, or records
- Right: detail panel, preview, or editor

### Design guidance

- Keep the divider subtle.
- Maintain strong visual priority for the currently active item.
- Ensure both panes remain usable at common laptop widths.
- Collapse to stacked or drawer patterns intentionally on smaller screens.

## Empty state pattern

Every major page type should define an empty state.

Include:

- Clear headline
- One-sentence explanation
- One primary action
- Optional secondary hint or docs link

Avoid empty states that feel like marketing copy when the user is trying to accomplish a task.

## Responsive page rules

- Reduce columns before reducing readability.
- Preserve action hierarchy on mobile.
- Avoid hiding critical actions inside overflow menus unless space truly requires it.
- Reorder sections only if the mobile task flow improves.

## Page review checklist

Before finalizing a page, verify:

- Is the main user task obvious immediately?
- Is the primary action easy to locate?
- Are sections separated mostly by spacing and hierarchy rather than excessive decoration?
- Does the page remain calm in dark mode?
- Would the layout still feel coherent with half as many shadows and borders?
