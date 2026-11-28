---
name: visual-explainer
description: Transform dense technical artifacts (such as Execution_Spec.md, implementation plans, RFCs, or architecture docs) into clear, scannable visuals. Use when the user provides a spec or plan artifact and asks for a visual explanation, diagram, mental model, or interactive HTML overview.
---

# Visual Explainer

Turn dense specifications (like `Execution_Spec.md`) into an intuitive, multi-view visual breakdown so the user can grasp the architecture, flow, dependencies, blast radius, and risks in minutes.

## When to Use

- The user provides an artifact (`Execution_Spec.md`, `implementation_plan.md`, RFC, design doc) and asks for a visual, diagram, interactive HTML overview, or plain-English walkthrough.
- Optionally, the user explicitly asks for a Markdown visual artifact alongside or instead of the default HTML export.

## Workflow

### 1. Distill the Source Artifact
Read the target artifact and extract five structured dimensions:
1. **Plain-English Mental Model (ELI5) & Risks**: What is being built, why it matters, key tradeoffs, and open risks/assumptions.
2. **System Architecture & Component Relationships**: Modules, services, data stores, and boundaries (what talks to what).
3. **Step-by-Step Execution / Data Flow**: Runtime sequence or happy-path + error-path flow from trigger to outcome.
4. **Task / Phase Dependency Graph & Critical Path**: Ordered phases, parallelizable workstreams, blockers, and the critical path.
5. **Before vs. After & Blast Radius**: What changes, what stays untouched, and which files/APIs/schemas are affected.

### 2. Generate the Interactive HTML Visual (Default)
1. If the user has not already specified an output directory, prompt them to choose one (for example, `./docs/` or the source file's directory).
2. Read [diagram-patterns.md](./references/diagram-patterns.md) before writing Mermaid blocks to ensure widely supported diagram types and syntax safety. Keep each diagram readable (~12–18 nodes max); split oversized specs by subsystem or phase.
3. Construct a JSON payload matching the schema below:
   ```json
   {
     "title": "Visual Overview: <Spec Name>",
     "source_file": "<path/to/Execution_Spec.md>",
     "eli5_summary": ["Bullet 1", "Bullet 2"],
     "risks": [{"level": "warning", "title": "Risk", "detail": "Explanation"}],
     "diagrams": {
       "architecture": "flowchart TD\n  ...",
       "execution_flow": "sequenceDiagram\n  ...",
       "dependencies": "flowchart LR\n  ..."
     },
     "blast_radius": [
       {"area": "Component", "before": "Current state", "after": "New state", "impact": "High"}
     ]
   }
   ```
4. Run [build_html.py](./scripts/build_html.py) (relative to this skill's directory) to inject the JSON into [html-template.html](./resources/html-template.html):
   ```bash
   python3 scripts/build_html.py --input payload.json --output "<output_dir>/visual_overview.html"
   ```
5. Share a clickable `file://` link (or relative path) to the generated HTML file.

### 3. Optional Markdown Visual Summary
Only when the user explicitly asks for a Markdown file, write `<output_dir>/visual_overview.md` containing:
- **Plain-English Summary**: 3–5 concise bullets + GitHub alerts (`[!IMPORTANT]`, `[!WARNING]`) for key risks and tradeoffs.
- **Mermaid Diagrams**: One focused diagram per view (Architecture, Execution Flow, Dependency/Critical Path).
- **Before vs. After & Blast Radius Table**: Side-by-side comparison table plus a concise list of affected files/interfaces.
- Share links to both the HTML file and the Markdown file.

## Validation

- Confirm every Mermaid block uses only widely supported diagram types (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `classDiagram`, `erDiagram`, `xychart-beta`).
- Confirm labels with parentheses or brackets are quoted (`id["Label (Detail)"]`) and contain no HTML tags.
- Verify `build_html.py` exited with code `0` and produced `<output_dir>/visual_overview.html`.
