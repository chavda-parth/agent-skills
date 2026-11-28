---
name: breakdown-task
description: Break down a software feature, bug fix, or implementation plan into small, self-contained, atomic coding tasks for incremental review. Use when the user asks to break down tasks, split work into smaller chunks, avoid reviewing troves of code at once, or prepare an execution plan after grilling a design.
---
# Breakdown Task

Decompose a software feature, update, or greenfield app plan into small, vertical, independently reviewable implementation chunks so code diffs stay small, testable, and easy to verify.

## When to Use

- The user explicitly invokes `breakdown-task` or asks to break a feature, update, or plan into smaller chunks.
- Following `grill-to-spec` once a technical specification is aligned and ready for execution.
- The user wants to avoid massive pull requests or reviewing large volumes of generated code at once.

## Core Principles

- **Small Diff Budget:** Target each chunk to touch roughly 1–3 files or ~50–150 lines of logic. If a chunk requires both heavy backend/core logic and full UI wiring, split them.
- **Vertical & Verifiable:** Every chunk must leave the codebase in a compiling, non-broken state with a concrete verification step (a unit test, CLI command, or observable behavior).
- **Strict Dependency Order:** Sequence chunks so foundational types, interfaces, and pure logic come first, followed by integration/wiring, and finally UI or polish.
- **One Chunk at a Time Execution:** Present the full roadmap upfront, then execute **only Chunk 1** (or wait for approval) unless the user explicitly asks to batch multiple chunks.

## Workflow

1. **Confirm Scope & Stack:** Briefly verify the target files, language/framework, and locked requirements from context (or `grill-to-spec` output).
2. **Generate the Chunk Roadmap:** Output a numbered sequence of atomic chunks. For each chunk, specify:
   - **Title & Goal:** One sentence describing what this chunk accomplishes.
   - **Target Files / Surface:** Which modules, classes, or files are created or modified.
   - **Acceptance Check:** How to verify this chunk works in isolation before moving to the next.
3. **Gate Execution for Review:**
   - Ask the user to confirm the chunk order or adjust granularity before generating code for **Chunk 1**.
   - During execution, generate code **strictly for the active chunk**, summarize the diff, and pause for review before advancing to the next chunk.

## Gotchas

- **Do not slice horizontally by layer only:** Avoid "Chunk 1: all models, Chunk 2: all services, Chunk 3: all tests." Bundle unit tests with the logic chunk they verify so every step is proven working immediately.
- **Do not dump code for all chunks at once:** The entire purpose of this skill is preventing large code reviews. Always stop after outputting the roadmap or the single active chunk.
- **Flag oversized chunks:** If a single requirement cannot fit cleanly into a small diff, split it into a minimal happy-path chunk first and an edge-case/hardening chunk second.
