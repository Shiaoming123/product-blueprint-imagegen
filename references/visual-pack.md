# Visual Pack

Use a visual pack when the product concept spans product strategy, UX, data, architecture, admin operations, and implementation. Each image should explain one decision surface and connect to the others through shared canon IDs.

For completed projects, load `existing-codebase-architecture.md` and use the existing-codebase pack when visuals must reflect real implemented code paths.

## Default Visuals

1. **Product overview and value loop**
   - Audience: executives, founders, cross-functional reviewers.
   - Shows: users, value proposition, core modules, product loop, success metrics.

2. **User journey and page transition flow**
   - Audience: PM, design, engineering.
   - Shows: roles, entry points, key screens, happy path, exception states.

3. **Prototype surface map and information architecture**
   - Audience: design and frontend.
   - Shows: navigation, page hierarchy, main actions, admin/user surface split.

4. **Design language, interaction states, and motion board**
   - Audience: design and frontend.
   - Shows: visual tone, component examples, state language, motion principles.

5. **Data flow and event/API lifecycle**
   - Audience: product analytics, backend, data engineering.
   - Shows: events, APIs, queues, stores, analytics, quality gates.

6. **System architecture and deployment boundaries**
   - Audience: engineering and infra.
   - Shows: clients, gateway, services, stores, integrations, environment boundaries, observability.

7. **Tech stack and engineering operations map**
   - Audience: implementation team.
   - Shows: frameworks, CI/CD, testing, monitoring, feature flags, rollback.

8. **Admin console, permissions, reporting, and governance loop**
   - Audience: operators, internal tooling, compliance.
   - Shows: admin roles, configuration, approval, audit logs, reports, alerts.

## Manifest Shape

Use JSON when the manifest will be validated by `scripts/validate_visual_pack.py`.

```json
{
  "product_canon": {
    "product": { "name": "Example Product" },
    "roles": [{ "id": "R1", "name": "Member" }],
    "modules": [{ "id": "M1", "name": "Recommendation Engine" }]
  },
  "visual_pack": [
    {
      "id": "V1",
      "title": "Product overview and value loop",
      "purpose": "Explain the closed-loop product concept.",
      "audience": "Executive and product review",
      "aspect_ratio": "16:9",
      "source_canon_ids": ["R1", "M1"],
      "required_labels": ["R1 Member", "M1 Recommendation Engine"],
      "module_colors": { "M1": "#2F6BFF" },
      "depends_on": [],
      "prompt": "..."
    }
  ]
}
```

## Prompt Template

```text
Use case: infographic-diagram
Asset type: Product blueprint visual <visual id>
Product canon: Use these exact IDs and labels: <canon refs>
Primary request: Create <visual title> for <product name>.
Audience: <audience>
Canvas: <aspect ratio>, clean presentation-grade layout.
Structure: <specific sections and flow>
Required labels: "<short exact label 1>", "<short exact label 2>"
Visual language: <style, palette, typography, component/motion cues>
Consistency constraints: Reuse the same module colors, role IDs, screen IDs, and arrow meanings as the rest of the pack.
Avoid: extra features, fake metrics, unreadable small text, decorative clutter, unmentioned services, unmentioned roles.
```

## Diagram Prompt Guidance

- Use short exact labels; avoid paragraphs inside images.
- For dense diagrams, specify large readable type, strong grouping, and whitespace.
- Use arrows consistently:
  - Solid arrow: direct user action or synchronous request.
  - Dashed arrow: async event, queue, or background job.
  - Dotted arrow: analytics, telemetry, or monitoring.
- In existing-codebase mode, add compact evidence tags such as `C1`, `F2`, or `B3` instead of long file paths inside the image.
- Use stable colors for modules and keep them identical across visuals.
- If a visual needs many labels, split it into two visuals rather than shrinking text.

## When Not To Use Raster Image Generation

Recommend Figma, Mermaid, SVG, HTML, or a report when:

- The diagram needs exact code-level architecture.
- The user needs editable text and shapes.
- The diagram has many small labels, schemas, or tables.
- The output must be version-controlled or diffable.
- Accessibility or translation of every label matters.
