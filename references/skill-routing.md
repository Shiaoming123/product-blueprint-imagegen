# Specialist Skill Routing

Route to the smallest useful set of specialist skills. The orchestrator owns the final Product Canon and visual pack; specialist skills provide grounded inputs.

## Installed Preferred Routes

| Domain | Preferred skills | Use for |
| --- | --- | --- |
| Existing codebase architecture | CodeGraph tools when available, targeted source inspection fallback | Tracing implemented entrypoints, callers/callees, services, data flows, jobs, and config before drawing architecture visuals. |
| Product/UI brief | `product-design:get-context` | Clarifying product surface, visual source, and interactivity expectations. |
| UX research | `product-design:research` | Current user pain, workflow friction, onboarding issues, support complaints. |
| UX audit | `product-design:audit` | Evidence-based review of an existing flow, screenshots, or journey. |
| Visual exploration | `product-design:ideate` | Image-based alternatives and design directions after a brief is confirmed. |
| Prototype | `product-design:prototype`, `product-design:image-to-code`, `product-design:url-to-code` | Building or translating selected visual targets. |
| Metrics and measurement | `data-analytics:design-kpis` | KPI frameworks, drivers, guardrails, and measurement plans. |
| Product/business analysis | `data-analytics:product-business-analysis` | Data-backed prioritization, opportunity analysis, business decisions. |
| Data quality and pipelines | `data-analytics:analyze-data-quality` | Grain, freshness, joins, duplicates, schema drift, source mismatch. |
| Charts and analytical visuals | `data-analytics:visualize-data` | Chart choices and quantitative visual design. |
| Frontend craft | `frontend-design`, `frontend-skill` | Distinct UI direction, component polish, motion, frontend aesthetics. |
| Raster image generation | `imagegen` | Creating or editing bitmap visuals after prompts are confirmed. |
| Figma artifacts | `figma:figma-use`, `figma:figma-generate-design`, `figma:figma-generate-diagram`, `figma:figma-generate-library`, `figma:figma-implement-motion` | Editable design, diagrams, design systems, or motion handoff. |
| Web app architecture | `vercel:nextjs`, `vercel:react-best-practices`, `vercel:shadcn`, `vercel:swr` | Next.js/App Router, React patterns, UI library choices, data fetching. |
| Deployment and ops | `vercel:deployments-cicd`, `vercel:vercel-cli`, `vercel:observability`, `vercel:env-vars` | CI/CD, preview/prod deployments, logs, monitoring, env management. |
| Server/data services | `vercel:vercel-functions`, `vercel:vercel-storage`, `vercel:auth`, `vercel:cron-jobs`, `vercel:vercel-queues` | Serverless/edge functions, databases, auth, scheduled jobs, async work. |
| Security | `security-threat-model`, `vercel:vercel-firewall`, `vercel:vercel-sandbox` | Threat modeling, WAF/security config, sandboxed execution. |

## Routing Rules

- Product Design `get-context` is the first stop for product UI/prototype work with missing brief details.
- For existing codebases, inspect code evidence before Product Canon finalization. Prefer CodeGraph for symbol search, context, trace, callers/callees, and impact; use targeted file reads only when CodeGraph is unavailable or insufficient.
- Data Analytics skills require real or provided data for evidence-backed claims. If data is missing, mark KPI/data sections as assumptions.
- Use Vercel skills only when the stack is Next.js/Vercel or the user asks for Vercel-compatible deployment.
- Use `security-threat-model` only when the user asks for threats, abuse paths, security architecture, or AppSec review.
- Use `imagegen` only after the visual pack is coherent and the user wants actual raster generation.
- When multiple routes apply, gather specialist inputs first, then reconcile them into the Product Canon.

## Optional External Skill Candidates

These were discovered through skills.sh and can be recommended after quality verification. Do not make them v1 hard dependencies.

| Need | Candidate | Observed installs |
| --- | --- | --- |
| PRD writing | `yonatangross/orchestkit@write-prd` | 216 |
| PRD writing | `modelscope.cn@prd` | 194 |
| PRD writing | `vladm3105/aidoc-flow-framework@doc-prd` | 178 |
| Software architecture | `vasilyu1983/ai-agents-public@software-architecture-design` | 716 |
| Software architecture review | `bbeierle12/skill-mcp-claude@software-architecture` | 102 |
| Data engineering | `sickn33/antigravity-awesome-skills@data-engineer` | 641 |
| Data and funnel analytics | `manojbajaj95/gtm-skills@data-and-funnel-analytics` | 107 |

Before recommending an external skill, verify source reputation, current availability, and whether the installed local skills already cover the need.
