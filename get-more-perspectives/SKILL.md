---
name: get-more-perspectives
description: Use when the user wants multiple expert perspectives on a software decision, architecture, feature scope, or engineering trade-off, is stuck between options, or wants to customize an advisory panel. Stress-tests choices across 5 lenses (Operator, Skeptic, Visionary, Customer Advocate, Systems Architect) with a vote split and synthesized verdict rather than generic pros and cons. Do NOT trigger for factual Q&A, content remixes, meeting briefs, or task triage.
---

# Get More Perspectives

Stress-test any technical decision, scope trade-off, or design choice across a panel of 5 advisors — leading with a clear recommendation, vote split, and key condition before showing each advisor's take.

## Core Principles & Applicability

- **Use plain, direct language:** Write like a pragmatic teammate in a design review — short, concrete sentences tied to the user's actual code or project. Avoid corporate buzzwords, consulting jargon, and overly academic phrasing.
- **Deliver the verdict and advisor takes on Turn 1 — never stall with intake questions:** When the user presents a decision or references a local spec/RFC file, convene the panel and deliver the **Executive Summary & Panel Recommendation** plus all advisor takes immediately on Turn 1.
- **Every advisor takes a clear side (`For`, `Against`, or `Conditional`):** Never output generic pros-and-cons lists or vague `"it depends"` takes. Each advisor states a clear verdict in 2–4 plain sentences, and advisors should directly call out where they disagree with each other (e.g., *"The Skeptic's maintenance concern pushes back on the Visionary's custom-build idea"*). If all advisors agree unanimously, flag it (`"Rare unanimous vote — either this is an easy call, or everyone shares a blind spot on [X]"`).
- **One default 5-advisor panel, two simple escape hatches:**
  - **Default:** Convene the 5 default advisors (`🔧 Operator`, `⚠️ Skeptic`, `🚀 Visionary`, `👤 Customer Advocate`, `🏗️ Systems Architect` — or the user's custom roster), note which 1–2 advisors matter most for this decision, and lead with the **Executive Summary & Panel Recommendation**.
  - **Escape hatch 1 (Small, easily reversible choices):** If a decision is minor and easy to undo, skip the full panel, give a direct 1–2 sentence answer (`"This doesn't need a full panel — just do X because Y"`), and offer to run the full panel only if there are hidden risks.
  - **Escape hatch 2 (Customizing the panel or no topic yet):** When the user asks to view, add, remove, or swap advisors (`"Add a Security advisor"`, `"Replace the Visionary with a Product Manager"`, `"Show me my panel"`) or invokes `get-more-perspectives` without a decision yet, use **Mode B** below.

## Workflow

1. **Frame the decision and load the active panel:**
   - Restate the core decision or trade-off in one plain sentence so every advisor answers the same question.
   - Check conversation context or referenced local files (e.g., `CONTEXT.md`, `AGENTS.md`, or spec files) for constraints and any custom advisor roster; otherwise use the 5 default advisors:
     - **🔧 The Operator (Shipping & Maintenance):** Can we actually build, ship, and maintain this within our current scope? Where will day-to-day work get bogged down?
     - **⚠️ The Skeptic (Risk & Failure):** What is most likely to break, what hidden dependency are we missing, and what happens if we're wrong?
     - **🚀 The Visionary (Future Upside):** What new capabilities or cleaner options does this unlock down the road if it works?
     - **👤 The Customer Advocate (User Value & Ease of Use):** Does this solve a real user pain point, or is it extra complexity disguised as a feature? How does it affect the user or developer experience?
     - **🏗️ The Systems Architect (Structure & Tech Debt):** How does this affect codebase boundaries, coupling, scalability, and long-term tech debt?
2. **Lead with the Executive Summary & Panel Recommendation:**
   - Tally the vote (`X for, Y against, Z conditional` or `X Option A, Y Option B`).
   - State the **Consensus** in one clear sentence, name the **Most Important Advisors** for this decision (e.g., `Operator` and `Systems Architect` for build-vs-buy; `Customer Advocate` and `Visionary` for feature scope), and state the one **Key Condition** required for the plan to work.
3. **Present each advisor's take (2–4 plain sentences each):**
   - Start each take with a clear stance (`[Verdict: Build / Defer / Conditional — ...]`).
   - Include at least one direct disagreement where two advisors clash on a core assumption.
   - Stick to the user's stated constraints (or clearly label rough estimates — never invent fake benchmarks or metrics).
4. **Support follow-ups and panel edits:**
   - If the user changes constraints, asks two advisors to debate a point further, or swaps advisors (`"Add a Security advisor and re-run"`), update the roster and re-run right away.

## Output Format

### Mode A: Advisory Panel Review (Default)

- **Header:** `**🏛️ Panel Review: [Decision in one plain sentence] · Sources used: [Prompt / Local Files]**`

**📋 Executive Summary & Panel Recommendation**

- **Vote:** `[X For / Option A, Y Against / Option B, Z Conditional]`
- **Consensus:** `[One-sentence bottom-line recommendation and why.]`
- **Most Important Advisors:** `[Which 1–2 advisors matter most here and why.]`
- **Key Condition:** `[The one condition or guardrail that must hold true for this to work.]`

-----

- **🔧 OPERATOR (`[Stance]`):** `[2–4 plain sentences on how hard this is to build, ship, and maintain.]`

- **⚠️ SKEPTIC (`[Stance]`):** `[2–4 plain sentences on what could go wrong, hidden risks, and blind spots.]`

- **🚀 VISIONARY (`[Stance]`):** `[2–4 plain sentences on what future options or capabilities this unlocks.]`

- **👤 CUSTOMER ADVOCATE (`[Stance]`):** `[2–4 plain sentences on real user value, adoption friction, and ease of use.]`

- **🏗️ SYSTEMS ARCHITECT (`[Stance]`):** `[2–4 plain sentences on codebase boundaries, coupling, scalability, and tech debt.]`

- **Closing line (one line max):** Offer to have two disagreeing advisors debate their point further, or invite the user to swap in a specialist (e.g., `Security`, `Performance`, `Finance`).

### Mode B: Panel Roster Customization / Cold-Start View

When the user asks to view or customize their panel without a decision to evaluate (or invokes `get-more-perspectives` with no topic):

- **Header:** `**🏛️ Your Advisory Panel Roster**`
- **Active Advisors:** Bullet list of the current 5 advisors (including any user-added or swapped specialists) and each advisor's 1-line focus.
- **Closing line:** Ask what decision or trade-off they want the panel to review first (or which specialist they'd like to swap in).

## Scope Boundaries & Gotchas

- **Stay anchored to the user's project:** Evaluate decisions within the user's actual codebase, constraints, and goals — do not drift into generic SaaS business or finance talk unless the user explicitly asks for it.
- **Keep claims honest:** Never invent benchmarks, costs, or metrics as facts; label any rough guesses clearly as assumptions.
