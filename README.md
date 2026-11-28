# Agent Skills

A portable, agent-agnostic collection of coding and planning skills designed to take an idea from early strategy to small, reviewable code diffs and visual architecture overviews.

## The Workflow Pipeline

1. **Decide** — Use `get-more-perspectives` to weigh trade-offs and pick an approach.
2. **Specify** — Use `grill-to-spec` to interrogate the plan and lock an Execution Spec.
3. **Build** — Use `breakdown-task` to slice and implement the work in small, verifiable chunks.
4. **Visualize** — Use `visual-explainer` to turn dense specs or plans into a scannable overview.

| Skill | Purpose | When to Use |
| :--- | :--- | :--- |
| **[get-more-perspectives](./get-more-perspectives/SKILL.md)** | Evaluates a decision or architecture trade-off across 5 engineering lenses (`Operator`, `Skeptic`, `Visionary`, `Customer Advocate`, `Systems Architect`) with a vote split and clear recommendation. | Before committing to a design, library, or scope decision. |
| **[grill-to-spec](./grill-to-spec/SKILL.md)** | Interrogates a plan across 5 dimensions (Data & State, Interfaces, Failure Modes, Scope, Verification) one high-leverage question at a time until an **Execution Spec** is locked. | Before writing code, to surface edge cases and hidden assumptions. |
| **[breakdown-task](./breakdown-task/SKILL.md)** | Slices a locked spec or feature into small, vertical, independently verifiable chunks (~1–3 files / ~50–150 lines each) and executes one chunk at a time. | When you want small, testable diffs instead of massive code dumps. |
| **[visual-explainer](./visual-explainer/SKILL.md)** | Distills a spec, RFC, or implementation plan into an interactive HTML overview (with Mermaid diagrams, risks, and blast-radius table) via [build_html.py](./visual-explainer/scripts/build_html.py). | When you want a scannable visual overview of a dense technical doc. |

---

## Installation

Copy any skill folder (or the whole set) into your agent's skills directory:

- **Project-local (shared with a repo):** Copy into `.agents/skills/<skill-name>/`
- **Global (personal):** Copy into `~/.gemini/skills/<skill-name>/` (or your agent's global skills folder)

> [!NOTE]
> `visual-explainer` uses Python 3 (standard library only, no `pip install` needed) to run `scripts/build_html.py` and loads Mermaid.js from jsDelivr CDN when viewing the generated HTML in a browser.

---

## Quick Usage

- **Stress-test an idea:** *"Use `get-more-perspectives` on whether we should add WebSockets or stick with polling."*
- **Lock down a spec:** *"Use `grill-to-spec` on this feature plan."*
- **Implement incrementally:** *"Use `breakdown-task` to split this Execution Spec into chunks."*
- **Visualize a spec:** *"Use `visual-explainer` on `Execution_Spec.md`."* (It will ask you where to save `visual_overview.html`; ask for a Markdown file too if you want `visual_overview.md`.)

## License

MIT
