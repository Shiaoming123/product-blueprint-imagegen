# Product Blueprint ImageGen

Product Blueprint ImageGen is a Codex skill for turning product ideas, PRDs, UX flows, architecture notes, data systems, admin-console requirements, completed codebases, and end-to-end product plans into coherent ImageGen-ready visual blueprint packs.

It is not a one-shot prompt enhancer. The skill first clarifies the product, builds a shared `Product Canon`, routes specialist work to relevant installed skills when available, then produces a self-consistent multi-image visual pack.

## What It Produces

By default, the skill produces:

- A clarified product brief
- A reusable Product Canon grounded in either planned requirements or inspected code evidence
- A visual-pack manifest
- A connected set of ImageGen / `gpt-image-2` prompts
- Validation notes for cross-image consistency

Actual image generation is intentionally a later step. The skill should ask for confirmation before generating raster images.

## When To Use

Use this skill when you want to visualize:

- Product-from-zero plans
- Completed projects that need architecture visuals based on real code logic
- PRDs and feature concepts
- Prototype page transitions and UX flows
- Design language, UI states, and motion direction
- User roles, personas, and permissions
- Data entities, events, APIs, and analytics flows
- System architecture, server design, deployment, and observability
- Core business implementation paths across UI, API, services, jobs, data stores, and integrations
- Admin console, reporting, governance, and operations loops

## Visual Pack Structure

The default pack contains 6-8 connected visuals:

1. Product overview and value loop
2. User journey and page transition flow
3. Prototype surface map and information architecture
4. Design language, interaction states, and motion board
5. Data flow and event/API lifecycle
6. System architecture and deployment boundaries
7. Tech stack and engineering operations map
8. Admin console, permissions, reporting, and governance loop

Each visual reuses stable Product Canon IDs such as `R1`, `W2`, `S3`, `M4`, and `D5` so the pack stays logically consistent.

For completed projects, the skill uses an evidence-grounded architecture pack instead:

1. Runtime entrypoint map
2. Core business flow trace
3. Domain module architecture
4. Data and integration flow
5. Frontend/product surface map
6. Admin and operations surface
7. Deployment and runtime topology
8. Architecture risk and follow-up map

These visuals reuse code evidence IDs such as `C1` for entrypoints, `F1` for traced implementation flows, and `B1` for runtime/data boundaries.

## Installation

Install with the Skills CLI:

```bash
npx skills add Shiaoming123/product-blueprint-imagegen@product-blueprint-imagegen
```

Or install manually:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/Shiaoming123/product-blueprint-imagegen.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/product-blueprint-imagegen"
```

## Example Prompt

```text
Use $product-blueprint-imagegen to turn this product idea into a coherent visual blueprint prompt pack:

I want to build an AI product operations platform for SaaS teams. It should include user research intake, feature prioritization, roadmap planning, experiment tracking, analytics dashboards, and an admin console. The final output should help product, design, engineering, and leadership understand the product from zero to launch.
```

Existing codebase example:

```text
Use $product-blueprint-imagegen to inspect this completed project and create an architecture visual prompt pack based on the real core business code paths.

Focus on the main onboarding workflow, how the frontend calls the API, how the backend services persist data, and what admin/ops surfaces exist. Stop at prompts first; do not generate images yet.
```

## How It Works

The skill follows this workflow:

1. Clarify product intent and output scope.
2. Select greenfield mode or existing-codebase mode.
3. For existing codebases, inspect real entrypoints, calls, modules, data flows, jobs, config, and deployment artifacts.
4. Route specialist work to relevant installed skills where useful.
5. Build a compact Product Canon.
6. Design a multi-image visual pack.
7. Validate naming, dependencies, canon references, module colors, and code evidence.
8. Produce prompts or generate images after confirmation.

## Specialist Skill Routing

When available, the skill can route work to:

- Product Design skills for product briefs, UX research, visual ideation, and prototypes
- Data Analytics skills for KPIs, data quality, business analysis, and charts
- Frontend design skills for UI language and motion
- Vercel skills for Next.js, deployment, storage, auth, and observability
- `security-threat-model` for security and abuse-path analysis
- `imagegen` for raster image generation after the visual pack is confirmed
- CodeGraph or targeted source inspection for completed-project architecture tracing

The skill still works without these dependencies; missing specialist skills are treated as fallbacks, not hard failures.

## Manifest Validation

If you produce a JSON visual-pack manifest, validate it with:

```bash
python scripts/validate_visual_pack.py manifest.json
```

The validator checks:

- Required visual fields
- Unique visual IDs
- Valid dependencies between visuals
- Canon IDs referenced by the visual pack
- Consistent module colors across visuals

## Repository Layout

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── clarifying-questions.md
│   ├── existing-codebase-architecture.md
│   ├── product-canon.md
│   ├── skill-routing.md
│   └── visual-pack.md
└── scripts/
    └── validate_visual_pack.py
```

## Design Principles

- Ask before generating when the product is broad or underspecified.
- Prefer a coherent visual pack over a single overloaded infographic.
- Keep one Product Canon as the source of truth.
- For completed projects, ground diagrams in source-code evidence rather than README-level summaries.
- Use exact short labels for in-image text.
- Recommend editable diagrams when precision matters more than raster aesthetics.
- Avoid inventing product, data, or architecture details that the user did not provide.

## License

MIT License. See [LICENSE](LICENSE).
