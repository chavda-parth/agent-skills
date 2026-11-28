# Mermaid Diagram Patterns

Use only widely supported Mermaid diagram types:
- `flowchart TD` / `flowchart LR` / `graph TD` / `graph LR`
- `sequenceDiagram`
- `stateDiagram-v2` / `stateDiagram`
- `classDiagram`
- `erDiagram`
- `xychart-beta`

**Never use** unsupported types such as `gantt`, `timeline`, `mindmap`, `quadrantChart`, or `gitGraph`. Represent phases and schedules with `flowchart LR` + subgraphs + Markdown tables.

## Syntax Safety Rules

1. **Quote special characters**: Wrap labels containing `()`, `[]`, `:`, or `/` in double quotes:
   `api["API Gateway (REST)"]`
2. **No HTML tags**: Never put `<br/>`, `<b>`, or `<i>` inside Mermaid node labels. Use spaces or short phrases instead.
3. **Keep node density low**: Aim for 6–18 nodes per diagram. Group related nodes in `subgraph` blocks.

---

## 1. System Architecture (`flowchart TD`)

```mermaid
flowchart TD
  client["User / Client"] --> api["API Layer"]
  subgraph core["Core Services"]
    api --> auth["Auth Service"]
    api --> worker["Job Worker"]
  end
  subgraph storage["Persistence"]
    worker --> db[("Primary DB")]
    worker --> queue["Task Queue"]
  end
```

## 2. Execution / Data Flow (`sequenceDiagram`)

```mermaid
sequenceDiagram
  participant U as User
  participant A as API
  participant W as Worker
  participant D as Database

  U->>A: Submit Request
  A->>D: Validate & Persist
  A-->>U: 202 Accepted
  A->>W: Enqueue Job
  W->>D: Update Status
```

## 3. Task / Phase Dependency Graph & Critical Path (`flowchart LR`)

Highlight critical-path nodes with a distinct `classDef` so blockers stand out immediately:

```mermaid
flowchart LR
  classDef critical fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#7f1d1d
  classDef normal fill:#f3f4f6,stroke:#4b5563,color:#111827

  subgraph p1["Phase 1: Foundation"]
    t1["1.1 Schema Migration"]:::critical
    t2["1.2 Config Setup"]:::normal
  end

  subgraph p2["Phase 2: Core Logic"]
    t3["2.1 Service Implementation"]:::critical
    t4["2.2 Unit Tests"]:::normal
  end

  subgraph p3["Phase 3: Rollout"]
    t5["3.1 Integration & Deploy"]:::critical
  end

  t1 --> t3
  t2 --> t3
  t3 --> t4
  t3 --> t5
  t4 --> t5
```

## 4. Before vs. After (`flowchart LR` or Table)

Prefer a Markdown table for detailed file/API blast radius, and optionally pair it with a compact `flowchart LR` showing old vs. new data paths.
