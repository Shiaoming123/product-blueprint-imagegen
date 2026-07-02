# Product Canon

The Product Canon is the single source of truth for the visual pack. Build it before writing prompts. Keep it compact enough to review, but stable enough that every visual can reuse the same IDs, labels, colors, and assumptions.

## Naming Rules

- Use stable short IDs:
  - `R#` for roles.
  - `W#` for workflows.
  - `S#` for screens.
  - `M#` for modules/services.
  - `D#` for data entities.
  - `E#` for events.
  - `I#` for integrations.
  - `A#` for admin capabilities.
  - `C#` for code entrypoints in existing-codebase mode.
  - `F#` for traced implementation flows in existing-codebase mode.
  - `B#` for runtime or data boundaries in existing-codebase mode.
- Reuse exact IDs and labels in every prompt.
- Do not invent missing architecture or data details. Use explicit assumptions when needed.
- Keep canonical labels short enough to render in images.

## Minimum Schema

```yaml
product:
  name:
  one_sentence:
  audience:
  platforms:
  success_criteria:
roles:
  - id:
    name:
    goals:
    permissions:
workflows:
  - id:
    name:
    trigger:
    happy_path:
    failure_states:
screens:
  - id:
    name:
    role_visibility:
    key_actions:
modules:
  - id:
    name:
    responsibility:
    owner:
data:
  entities:
    - id:
      name:
      source:
      sensitivity:
  events:
    - id:
      name:
      producer:
      consumer:
  metrics:
    - id:
      name:
      definition:
      owner:
architecture:
  clients:
  services:
  stores:
  integrations:
  deployment:
  observability:
codebase:
  repo_root:
  scope:
  entrypoints:
    - id:
      label:
      evidence:
  core_flows:
    - id:
      label:
      path:
      evidence:
  boundaries:
    - id:
      label:
      type:
      evidence:
admin:
  capabilities:
    - id:
      name:
      role:
      audit_requirement:
visual_language:
  style:
  typography:
  palette:
  components:
  motion:
constraints:
  must_include:
  must_avoid:
  assumptions:
  open_questions:
```

## Consistency Checklist

- Every visual references canon IDs rather than renamed concepts.
- User journey screens match the prototype surface map.
- Data flow entities match the architecture stores and services.
- Admin capabilities map to roles and audit requirements.
- Metrics map to events or data sources.
- Visual language does not contradict target audience or product type.
- Existing-codebase mode diagrams cite code evidence for entrypoints, flows, modules, data boundaries, and deployment claims.
- Security, privacy, and operational claims are either user-provided or marked as assumptions.

## Example Canon Fragment

```yaml
product:
  name: "FieldOps Copilot"
  one_sentence: "Mobile-first dispatch and incident assistant for field service teams."
roles:
  - id: R1
    name: Dispatcher
    goals: "Assign urgent jobs and monitor SLA risk."
    permissions: "Create jobs, reassign technicians, approve escalation."
  - id: R2
    name: Technician
    goals: "Receive jobs, capture evidence, complete checklists."
    permissions: "View assigned jobs, upload evidence, request help."
workflows:
  - id: W1
    name: Incident dispatch
    trigger: "New urgent incident arrives."
    happy_path: "Triage -> assign -> navigate -> resolve -> report."
    failure_states: "No technician, missing location, failed evidence upload."
modules:
  - id: M1
    name: Dispatch Engine
    responsibility: "Prioritize incidents and recommend assignments."
data:
  entities:
    - id: D1
      name: Incident
      source: "CRM webhook"
      sensitivity: "Customer address and incident notes."
```
