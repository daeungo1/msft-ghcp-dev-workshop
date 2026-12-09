---
description: 'Team frontend rules for React + TypeScript: design tokens only, shared AppShell, a single API client, and explicit loading, empty, and error states'
applyTo: 'frontend/src/**/*.ts, frontend/src/**/*.tsx, frontend/src/**/*.css'
---

# Team Frontend Rules

React frontend code에 적용하는 팀 규칙입니다.

## Styling

- Build screens from the `team-*` classes in `src/styles/components.css`. Follow the `team-ui` skill for page patterns and markup.
- Use CSS variables from `src/styles/tokens.css` for every color, radius, spacing, and font size value.
- Do not write color literals such as `#2563eb` or `rgb(...)` outside `tokens.css`, including inline styles.
- Do not edit `tokens.css`, `base.css`, or `components.css`. Copy them from the `team-ui` skill assets when the standard changes.
- Do not add CSS frameworks, UI libraries, or icon libraries.

### Good Example

```css
.notice-pin { border-inline-start: 3px solid var(--color-accent); }
```

### Bad Example

```css
.notice-pin { border-left: 3px solid #0a776b; }
```

## Layout

- Render every screen inside the shared `AppShell` component.
- Start each screen with `team-page-heading` and exactly one `h1`. Do not skip heading levels.
- Use one primary button per screen.

## API Calls

- Call the backend through functions in `src/api.ts` only. Do not call `fetch` in components.
- Show the backend `error.message` to the user. Do not treat a failed request as success.

## UI States

- Render loading, empty, and error states explicitly, in the place where the data appears.
- Mark them with `data-state="loading"`, `data-state="empty"`, `data-state="error"`.
- Use a skeleton for loading. Do not use spinners.

## Forms and Accessibility

- Connect every input to a `label`. Do not use a placeholder as the label.
- Link error and hint text to the input with `aria-describedby`, and set `aria-invalid` on invalid inputs.
- Keep the user's input when a request fails.
- Set `aria-busy="true"` and disable the submit button while a request is in flight.
- Announce errors with `role="alert"` and successes with `role="status"`.
- Use `button` or `a` for anything clickable.

## TypeScript

- Do not use `any`.

## Testing

- Write one component test per acceptance criterion from the user's point of view.

## Validation

- Tests: `cd frontend && npm test`
- Build: `cd frontend && npm run build`
- Conformance: run the `team-check` skill
