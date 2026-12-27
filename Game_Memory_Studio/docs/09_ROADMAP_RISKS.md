# 12 — Roadmap, effort, risk register and ADR
## 1. Roadmap proposed
Person-weeks are effort ranges, not calendar guarantees. AI can accelerate code generation but integration verification on Windows and independent review remain necessary.
| Milestone | Scope | Effort estimate | Exit |
|---|---|---:|---|
| P0 | repo, contracts, package/architecture POCs, test target | 1–2 | G0 |
| V1 | target, picker, read/map/HEX, first/next scan, watch, project export, shell | 5–9 | G1 |
| V2 | snapshots/structures/ASM/static+events+correlation | 7–12 | G2 |
| V3 | approved automation QA bridge, full replay, release hardening | 3–5 | G3 |
| V3.1/M16 | AI gateway, adapters, tool/report pipeline, mock/consent tests, optional runner | 3–6 additional | G4 |
| Total | design + build + integration including AI | 19–34 person-weeks | tested release |
Estimate assumes competent C# developers with AI support, existing libraries, restricted scope, no custom kernel/advanced live debugger. Four roles may execute parallel portions but critical path and integration overhead prevent simple divide-by-four. Replan after P0 measurements; budget extra for target-specific permitted compatibility.
## 2. First five working sessions
1. Lead: create solution/ADR + package lock; confirm Windows SDK/.NET; freeze contract types; build x64 WPF shell.
2. QA: build own test target x86 and x64, fake backend with holes/exit/cancel, unit/contract tests.
3. Windows: own fixture attach/query/read + permission tests; Data AI runs scanner fake tests; UX fake screens.
4. Storage: project/export V1; Data integrate reader; Watch stale/refresh; UI wire workflow.
5. Integration: full fixture test, log issues with severity, performance baseline and only then add V2 dependencies.
## 3. Priorities
V1 must deliver vertical slice users actually use. Don't start Ghidra, ETW, correlation, complex pointer/structure systems or QA automation before scan/watch/export flow stable. No C++ rewrite until profiler identifies bottleneck. V2/V3 feature flags must be truthful.
## 4. Risk register
| ID | Risk | Impact | Mitigation / trigger |
|---|---|---|---|
| R01 | pixel → code not directly possible | High | WindowOnly, evidence stages, controlled fixture verification; no exact promise |
| R02 | x86 vs x64 size misunderstandings | High | x64 host + target architecture width, checked arithmetic, fixtures both |
| R03 | PID reuse, process exit | High | Session identity + start time, cancel and stale invalidation |
| R04 | memory changes during scan | High | capture intervals, best-effort coverage, avoid atomic claim |
| R05 | unreadable data interpreted as zero | High | valid ranges, partial/missing flags, oracle tests |
| R06 | scan excessive RAM/time | High | scope preview/caps, pooled bounded buffers, paging, benchmark |
| R07 | provider permissions and ETW data loss | High | capability report, dropped indicator, no automatic elevation |
| R08 | code address and disk offset mixed | High | typed AddressRef, exact fingerprint mapping |
| R09 | static decompilation mistaken as source | Medium | status and source metadata, no guarantee |
| R10 | conflicting edits from several AI | High | one owner, frozen Contracts, RFC, independent QA |
| R11 | licensing/dependency version issues | High | central restore lock & notices, review transitives, POC |
| R12 | exposing memory data/secrets | High | local first, selective redaction, no default raw export or remote trace |
| R13 | target-specific constraints or terms | High | authorized scope and fixture; refuse unsupported access rather than bypass |
| R14 | visual UI sluggish large result | Medium | pagination/virtualization/batched updates |
| R15 | state automation unsafe stale actions | High | fixture API only, freshness/stop/rate/deadline, dry run |
| R16 | scope creep (debugger/kernel/features) | High | defer, classify out-of-scope, review separate authorization |
| R17 | Windows-only tests unavailable to AI | High | report NOT RUN, use Windows CI/owner PC, don't claim actual behavior |
| R18 | data migration loss | High | transactional backup, hash, recovery preview, schema tests |
## 5. ADRs for owner to accept/revise
ADR-001 .NET 10/WPF/x64 host, C# managed first. Alternatives WinForms/C++ hybrid, slower UI layering or higher complexity. 
ADR-002 x86/x64 target support V1; no ARM64.
ADR-003 Read-only/authorized targets only; fixture automation interface separate. Mandatory policy.
ADR-004 Iced decoder rather than native Capstone/Zydis. 
ADR-005 TraceEvent not custom driver; monitored coverage honest. 
ADR-006 SQLite metadata + file artifacts, no storing every byte in DB. 
ADR-007 Contracts v1 freeze before parallel code, independent fixture first.
ADR-008 Confidence stages ordinal with evidence, not fake probability.
ADR-009 Optional Ghidra external adapter, not internal decompiler.
ADR-010 Scoped validation first; bounded offline Pointer Candidate Explorer on authorized snapshots as separate POC, no unrestricted live pointer scan.
ADR-011 User visible project reopen offline and no stealth reconnect.
ADR-012 No external AI service calls by default; optional M16 explicit profile/key, outbound preview & consent, budget, redacted context. Local export still available.
ADR-013 Fixed G00–G10 group registry, worktree per ticket, approved path guard and merge gate.
ADR-014 v1.2 G08 owns ALL XAML/VM/page adapters (prototype UI starter), domain groups only services, bootstrap/contracts G00, route manifest authority.
ADR-015 Provider-neutral AI contracts + REST adapters; optional Codex agent only isolated assigned worktree.
All are design recommendations, not user approvals. User/Lead accepts or amends before implementation.

## AI/governance risks
- R19 API provider drift/entitlement cost: capability POCs, per-profile fallback none without approval, mock reports.
- R20 secret exposure/prompt injection: masked vault, least context selection, approval scoped by provider/hash/tool, treat external text as untrusted data.
- R21 AI hallucination: report stage proposed/correlated/insufficient, independent fixture/evidence confirms.
- R22 agent editing wrong paths: separate worktrees, trusted assignment, path gate, no main merge.
- R23 UI collision: route manifest and namespace/resource key unique, app shell owner, composition root owner, independent DI/route tests.
