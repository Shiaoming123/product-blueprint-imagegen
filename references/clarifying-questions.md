# Clarifying Questions

Ask only the missing questions that materially change the Product Canon or visual pack. If the user already supplied an answer, summarize it instead of asking again.

## Minimum Gate

Before producing final prompts, know:

- Product: What problem does it solve, for whom, and what is the core success moment?
- Users: Who are the primary user, secondary user, and admin/operator roles?
- Platform: Web, mobile, desktop, mini app, internal tool, API product, or multi-platform?
- Core flows: What are the top 3 workflows the product must support?
- Visual source: Is there a design system, screenshot, Figma, competitor, brand, or style direction to match?
- Data: What entities, events, metrics, and source systems matter?
- Architecture: Preferred stack, integrations, auth, sensitive data, expected scale, and deployment model?
- Output: Prompt pack, actual generated images, editable diagrams, prototype, or implementation plan?

## Product And Market

- What is the target segment and usage context?
- What user pain or business opportunity makes this worth building?
- What is explicitly out of scope for v1?
- What existing product or workflow is being replaced?
- What must be true for the product to count as successful?

## UX And Visual Design

- What should the product feel like: utilitarian, premium, playful, technical, editorial, enterprise, consumer, or something else?
- Which screens are required in the first visual pass?
- What states must be shown: empty, loading, success, error, permission denied, review pending, offline?
- Are motion details conceptual, implementation-ready, or just style direction?
- Should visuals look like wireframes, polished product mockups, diagrams, or presentation infographics?

## Data And Analytics

- What are the canonical entities and identifiers?
- Which user events must be tracked?
- What KPIs, guardrails, and operational metrics matter?
- What dashboards or reports must admins or operators see?
- Are there privacy, retention, lineage, quality, or audit requirements?

## Architecture And Engineering

- What client apps, services, stores, queues, workers, and third-party integrations are expected?
- What auth model and permission boundaries are required?
- What data is sensitive or regulated?
- What scale assumptions should diagrams reflect?
- What operational concerns matter: logging, tracing, alerts, rollback, feature flags, backup, rate limits?

## Admin And Operations

- Who uses the admin console?
- What can admins configure, approve, audit, override, or export?
- What role hierarchy and permission model is required?
- What manual review workflows or exception states exist?
- What server-side jobs, queues, or scheduled processes need visibility?

## Output And Fidelity

- Should the result optimize for executive communication, design exploration, engineering handoff, investor pitch, or implementation planning?
- Should text inside images be English, Chinese, bilingual, or mostly symbolic?
- Are images meant to be raster assets, or should diagrams be editable in Figma/Mermaid/SVG?
- Should actual image generation happen now, or should the output stop at prompts?
