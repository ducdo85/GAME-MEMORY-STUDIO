# FINAL Work-order execution table
**plan.json is source of truth; dependencies must be Accepted, optional DisabledApproved only with explicit reason.**
| Work order | Group | Stage | Prerequisites | Deliverable |
|---|---|---|---|---|
| WO-000 | G00 | P0 | None | Create actual solution, empty feature projects, shared contracts/ports and safe mock capabilities, scheduler, policy, dependency locks, CI, path guard and contract/API tests. |
| WO-000-B | G00 | P0 | WO-000 | Finalize QuickInspect, Verification and Capture DTO/ports, commands/route/overlay registry, presentation contracts and hash. Freeze combined contract v1.4. |
| WO-015-A | G09 | P0 | WO-000-B | Independent test target x86/x64, own UIA and custom canvas, deterministic fake reader/event source, ground truth and test matrix. |
| WO-010 | G01 | V1 | WO-015-A | Authorized process/session/module catalog, identity and reference resolver. |
| WO-020 | G01 | V1 | WO-010 | Window picker and UIA async inspector. |
| WO-030 | G01 | V1 | WO-010 | Read-only memory region map and reader port. |
| WO-040-A | G02 | V1 | WO-015-A | Typed scan job/filter/lineage with fake provider; no native APIs. |
| WO-040-B | G02 | V1 | WO-040-A, WO-030 | Wire scanner to approved reader on own fixture. |
| WO-050 | G02 | V1 | WO-030, WO-120-A | Watch list scheduler, freshness, bookmark definitions and persist approved references. |
| WO-120-A | G06 | V1 | WO-000-B | V1 project storage, JSON/CSV export, redaction, reopen offline. |
| WO-140-A | G08 | V1 | WO-020, WO-040-B, WO-050, WO-120-A | Validate prototype on Windows (may mock-design earlier after freeze), implement G08 shell and V1 page adapters, gate unavailable future routes. |
| WO-015-B | G09 | V1 | WO-140-A | Independent V1 E2E, perf baseline, permissions, cancel, exported evidence. |
| WO-020-B | G01 | QUICK | WO-020, WO-015-B | Authorized hover observation, hotkey lifecycle, DPI and scope; optional screenshot provider capability POC. |
| WO-040-C | G02 | QUICK | WO-040-B, WO-050, WO-015-B | Repeat Verification shortlist, immutable 2/3 action trials and no-action control; per-candidate coverage/match and timestamps. |
| WO-120-D | G06 | QUICK | WO-120-A, WO-020-B, WO-040-C | Capture frozen visible/context bundle, view revision, selected/retained scope, checksums/redaction. Optional approved screenshot only if provider POC. |
| WO-140-E | G08 | QUICK | WO-020-B, WO-040-C, WO-120-D, WO-140-A | G08 HUD compact/expanded/pin, synced inspector, trial panel and capture preview. Use quick manifest; full code links gated pending V2. |
| WO-060 | G03 | V2 | WO-030, WO-120-A, WO-015-B | Snapshot format/capture/import/diff; offline reader semantics. |
| WO-070 | G03 | V2 | WO-060 | Typed structure and bounded offline reference/path validation/explorer against approved snapshots. |
| WO-080 | G04 | V2 | WO-030, WO-060 | Iced decoder and authorized selected-byte/pattern inspection. |
| WO-090 | G04 | V2 | WO-080, WO-120-A | Authorized PE/symbol/static import; optional Ghidra capability. |
| WO-100 | G05 | V2 | WO-010, WO-120-A, WO-015-B | ETW capability and bounded fixture timeline. |
| WO-120-B | G06 | V2 | WO-120-A, WO-060, WO-100, WO-070 | Storage migrations/events/snapshot/structure/evidence/export. |
| WO-110 | G05 | V2 | WO-020, WO-050, WO-060, WO-080, WO-100, WO-120-B | Marker/time/evidence correlation, controlled fixture validation stage. |
| WO-110-B | G05 | V2 | WO-110, WO-020-B, WO-040-C, WO-090, WO-120-D | Link HUD/candidate/code evidence and trial records, distinguish explicit source vs hypothesis. |
| WO-140-B | G08 | V2 | WO-070, WO-090, WO-110-B, WO-140-E | G08 bind V2 pages and approved code linkage into Quick inspector, no extra view ownership. |
| WO-015-C | G09 | V2 | WO-140-B | Independent V2 acceptance with snapshots/structures/ASM/events/correlation. |
| WO-015-F | G09 | V2 | WO-140-E, WO-110-B, WO-140-B | Independent Quick HUD, trial and capture suite incl full evidence link upgrade. |
| WO-130 | G07 | V3 | WO-015-C, WO-015-F, WO-015-A, WO-120-B | Fixture-only approved QA bridge, replay/dry-run. |
| WO-140-C | G08 | V3 | WO-130 | G08 QA screen adapter and scope/stop UI. |
| WO-015-D | G09 | V3 | WO-140-C | Independent QA bridge integration. |
| WO-160-A | G10 | AI | WO-000-B | Provider-neutral gateway/adapter mocks, capability profile/secret storage port & error semantics. No UI. |
| WO-160-B | G10 | AI | WO-160-A | REST adapters GPT/Claude/Gemini/Grok/Muse, model capability negotiation, consent/budgets. Live test only keys+cost approval. |
| WO-120-C | G06 | AI | WO-120-B, WO-160-A | AI report persistence and export references via shared port. |
| WO-160-C | G10 | AI | WO-160-B, WO-120-C, WO-015-C | Context builder, tool broker, compare/debug/reverse assistant report. |
| WO-160-D | G10 | AI | WO-160-C | Optional isolated Codex runner with explicit worktree/ticket, proposed diff and allow-listed tests only. |
| WO-160-E | G10 | AI | WO-160-C, WO-120-D, WO-015-F | Approved selected capture review via gateway. |
| WO-140-D | G08 | AI | WO-160-E, WO-160-D, WO-120-C, WO-140-C | G08 AI Provider/Workspace/Review/Debug pages and capability-disabled states. |
| WO-015-E | G09 | AI | WO-140-D, WO-015-D | Independent AI/governance and final integrated gate. |
