# Existing Codebase Architecture Visualization

Use this workflow when the user wants to generate visuals for an already implemented project. The output must reflect the real core business architecture and code logic, not just the README, a product description, or inferred best practices.

## Goal

Convert a completed or partially completed project into an evidence-grounded visual blueprint pack:

- What the product actually does.
- Which code paths implement the core business flows.
- How UI/API/service/data layers connect.
- Where background jobs, integrations, auth, admin, and observability live.
- Which architecture claims are proven by code and which remain assumptions.

## Required Inputs

Collect or infer:

- Repository root or in-scope path.
- The business feature, workflow, or product surface to visualize.
- Target audience: product, engineering, onboarding, leadership, investor, security, or operations.
- Desired output: prompt pack, actual images, editable diagrams, or an architecture report.
- Whether to include security, deployment, data lineage, admin tooling, or all of them.

If the user says "the whole project," first identify the dominant entrypoints and core workflows, then propose a bounded visual pack. Do not try to inspect every file equally.

## Inspection Order

Prefer CodeGraph when available:

1. Check index readiness or initialize/sync as appropriate for the project environment.
2. Use architecture-level context calls for the main product area.
3. Trace core paths from UI/API entrypoints to services, stores, jobs, and integrations.
4. Explore source for surfaced symbols only after the graph narrows the path.

If CodeGraph is unavailable, use targeted source inspection:

1. Read repo manifests and top-level docs only to orient: package files, config, deployment files, app entrypoints.
2. Identify runtime entrypoints:
   - Web routes, API handlers, controllers, routers.
   - CLI commands, workers, queues, cron jobs.
   - Mobile/app screens or navigation roots.
3. Identify business modules:
   - Domain services, use cases, workflows, orchestration layers.
   - State machines, reducers, agents, planners, executors, pipelines.
4. Identify data and integration boundaries:
   - Schemas, ORM models, migrations, repositories, data access.
   - External APIs, SDK clients, webhooks, queues, caches, object storage.
5. Identify admin/ops surfaces:
   - Admin routes, dashboards, feature flags, config, audit logs, moderation, approvals.
6. Identify deployment and runtime:
   - Docker, Vercel, CI/CD, env config, serverless functions, background workers, observability.

## Evidence Rules

- Every architecture claim should map to file paths, symbols, configs, or traced call paths.
- Distinguish `confirmed_by_code`, `inferred_from_config`, and `assumption`.
- Do not invent unobserved services, databases, queues, or admin features.
- Do not treat tests, mocks, examples, or old docs as runtime behavior unless the user asks for test architecture.
- Do not show secrets, tokens, private URLs, or sensitive implementation details in final image prompts.
- For proprietary codebases, use conceptual labels in prompts and keep sensitive names out of generated images unless the user explicitly wants internal diagrams.

## Code Evidence Summary

Before writing final prompts, produce a compact summary like:

```yaml
code_evidence:
  repo_root:
  scope:
  entrypoints:
    - id: C1
      label:
      evidence: "path/to/file.ts:line or symbol"
  core_flows:
    - id: F1
      label:
      path: "UI route -> API handler -> service -> store -> integration"
      evidence:
        - "path/to/ui.tsx"
        - "path/to/api.ts"
        - "path/to/service.ts"
  data_boundaries:
    - id: B1
      label:
      evidence:
  assumptions:
    - "..."
```

Use `C#` for code entrypoints, `F#` for implementation flows, and `B#` for runtime/data boundaries. These can be referenced by visuals alongside Product Canon IDs.

## Existing-Codebase Visual Pack

Use this pack when the user asks for architecture images from an implemented project:

1. **Runtime entrypoint map**
   - Shows UI routes, API handlers, workers, cron jobs, and external triggers.
   - Must cite `C#` entrypoint IDs.

2. **Core business flow trace**
   - Shows the main user/business workflow from input to persisted state or external action.
   - Must cite `F#` flow IDs and avoid unrelated modules.

3. **Domain module architecture**
   - Shows business modules, service ownership, orchestration, shared utilities, and boundaries.
   - Distinguish confirmed dependencies from inferred relationships.

4. **Data and integration flow**
   - Shows schemas, repositories, queues, caches, analytics, webhooks, external APIs, and storage.
   - Must align with actual code evidence.

5. **Frontend/product surface map**
   - Shows implemented screens, navigation, state sources, and feature surfaces.
   - Use when the project has a UI.

6. **Admin and operations surface**
   - Shows implemented admin features, config surfaces, logs, audit paths, approvals, and dashboards.
   - Skip if the codebase has no admin/ops surface.

7. **Deployment and runtime topology**
   - Shows deployment units, env boundaries, CI/CD, scheduled jobs, observability, and runtime services.
   - Include only confirmed runtime artifacts or clearly marked assumptions.

8. **Architecture risk and follow-up map**
   - Shows ambiguous boundaries, hidden coupling, missing observability, unverified assumptions, and recommended follow-up traces.
   - Use when the inspection finds gaps or when the user wants engineering review.

## Prompt Template

```text
Use case: infographic-diagram
Asset type: Existing-codebase architecture visual <visual id>
Primary request: Create <visual title> for the implemented project <project name>.
Code evidence: Use these exact evidence IDs and labels: <C/F/B refs>. Do not add unobserved services or data stores.
Audience: <audience>
Canvas: <aspect ratio>, clean architecture handoff layout.
Structure: <entrypoints -> modules -> data/integrations -> runtime boundaries>
Required labels: "<short exact label 1>", "<short exact label 2>"
Evidence style: Use small evidence tags like "C1", "F2", "B1"; avoid exposing sensitive file paths in the image unless requested.
Consistency constraints: Reuse Product Canon IDs, evidence IDs, module colors, and arrow meanings across the pack.
Avoid: speculative components, fake queues, fake databases, unreadable source code snippets, secrets, private URLs, decorative clutter.
```

## When To Stop And Ask

Ask before proceeding when:

- The repo/path is missing and cannot be inferred.
- Multiple apps or services could be the target.
- The user asks for "business architecture" but the core workflow is unclear.
- Code evidence contradicts docs or the user's description in a way that changes the diagrams.
- The user wants actual images but the inspected architecture contains sensitive internal names.
