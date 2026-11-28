---
name: grill-to-spec
description: Stress-test and interrogate a software design, feature plan, architecture, or implementation proposal before writing code. Use when the user asks to grill them, interrogate their plan, align a plan to execution, surface edge cases, or validate assumptions before coding.
---
# Grill to Spec

Interrogate a software plan, feature design, or architectural proposal to expose hidden assumptions, edge cases, and execution gaps before any code is written.

## When to Use

  - The user explicitly invokes `grill-to-spec` or asks to be grilled on a software plan, feature addition, or app idea.
  - A technical plan needs to be aligned with execution realities (constraints, state management, failure modes, scope boundaries) prior to task breakdown or implementation.
  - Transitioning from high-level strategic validation (such as `get-more-perspectives`) into concrete technical specification.

## Workflow

1.  **Audit the Plan Silently:** Scan the user's proposal for unstated assumptions across five dimensions:
    
      - **Data & State:** Schema changes, persistence, concurrency, migration, and invalid states.
      - **Interfaces & Contracts:** API boundaries, inputs/outputs, error propagation, and backward compatibility.
      - **Failure Modes & Edge Cases:** Network drops, empty/malformed inputs, resource limits, and rollback paths.
      - **Scope & Constraints:** Hard limits (memory, platform, dependencies, timeline) and what is explicitly out of scope.
      - **Verification:** How each behavior will be tested or proven working without manual guesswork.

2.  **Ask One High-Leverage Question at a Time:**
    
      - Identify the single unstated assumption most likely to cause a rewrite if wrong, and ask **only that one question** per turn.
      - Phrase the question concretely with trade-offs or concrete defaults rather than open-ended "what about X?" prompts (e.g., *"Should offline writes fail fast with an error, or queue locally and reconcile on reconnect?"*).
      - Keep your turn brief—do not dump a preview list of upcoming questions or lecture on the risks before getting the user's answer.
      - Never ask a question already answered in the prompt or established context.

3.  **Iterate One Question at a Time Until Aligned:**
    
      - Acknowledge the user's answer briefly, silently update your mental model of the plan, and ask the **next single highest-risk question**.
      - Repeat until critical ambiguities across the five dimensions are resolved.
      - Once resolved, present a concise **Execution Spec** capturing locked-in decisions, explicit non-goals, and resolved edge cases, and declare the plan **Execution-Ready**.

4.  **Handoff:**
    
      - Once Execution-Ready, prompt the user to run `breakdown-task` to slice the locked spec into reviewable implementation chunks.

## Gotchas

  - **Strictly one question per turn:** Never ask multiple questions, sub-questions, or "while we're at it" follow-ups in a single response. One question only.
  - **Do not write implementation code during grilling:** Keep focus strictly on locking down requirements, contracts, and edge cases.
  - **Avoid trivia:** Skip bike-shedding variable names or formatting; focus on structural decisions that affect architecture, data flow, or review boundaries.