# 10 — Điều phối nhiều AI (Work Breakdown Structure)
## 0. FINAL fixed group IDs (plan.json is authoritative)
G00 = Lead M00; G01 = Windows M01–03; G02 = Scanner M04–05; G03 = Offline M06–07; G04 = Binary M08–09; G05 = Observability M10–11; G06 = Storage M12; G07 = Automation M13; G08 = UI shell M14; G09 = QA M15; G10 = AI M16. See governance/group-registry.json and agents/Gxx.md. Each WO has exactly one owner group; no self assignment. FINAL all UI feature screens + shell/theme/UX owned G08, domain groups service logic only. G08 uses ui-starter prototype. G00 controls bootstrap/contracts.
## 1. Bộ vai trò
- **AI Lead / Integrator**: M00, contract release, review & merge, roadmap, ADR. Không viết lại mọi module.
- **AI Windows**: M01, M02, M03; tập trung API, scope, identity, resource lifecycle.
- **AI Data Core**: M04, M05; scan semantics, comparisons, watch; fake backend trước live.
- **AI Offline Structure**: M06, M07; snapshot/schema/reference validation.
- **AI Binary**: M08, M09; decoder, static/symbol, provenance.
- **AI Observability**: M10, M11; ETW/timeline & correlation.
- **AI Storage**: M12; SQLite, artifacts, export/schema.
- **AI Automation QA**: M13; fixture semantic adapter/dry-run; không raw memory.
- **AI UX**: M14 all approved WPF screens/viewmodel adapters, fake before integration.
- **AI Tester/Reviewer**: M15; fixtures, verification independent of implementers.
- **AI Gateway**: M16 (G10), API profiles, provider adapters, tool broker, AI debug and reports, no UI source.
Số AI là vai trò, không nhất thiết chạy 10 AI cùng lúc. Có thể dùng 4 AI/worktree theo từng wave; người dùng là product owner chốt ADR.

## 2. Dependency DAG / critical path
```text
M00 → M15 fake + own target ──────────────────────────┐
  ├─→ M01 → M03 → M04 → M05 (V1 vertical slice)       │
  │    └─→ M02                                       │
  ├─→ M12 persistence/export (mock-first)              │
  └─→ M14 shell (mock-first)                           │
M03 + M12 → M06 → M07                                  │
M03 + M06 → M08 → M09 static                     (V2)  │
M01 → M10 → M11 (also M02/05/06/08/12)                 │
M12 + M15 fixture API → M13
M00 + M12 evidence + mock ports → M16 AI gateway; M08/09/10/11 real evidence later                      (V3)  │
M15 independently tests every module and integration ─┘
```
Critical path: Contracts freeze → fixture+reader → first scan/rescan+watch → export+UI → V1 integration. M01/M03 must provide real provider for V1; M14 can develop using fake while modules are pending. M12 schema can begin immediately after contracts freeze but migrations scoped by version.

## 3. Work orders
| Task | Owner | Deliverable precise | Depends | Gate |
|---|---|---|---|---|
| WO-000 | Lead | repo skeleton, Contracts exact C#, DI, error, job/policy, ADR, packages lock and fake port signatures | none | G0 |
| WO-015-A | QA | own fixture x86/x64, deterministic fake backend & oracle, test skeleton | M00 frozen | G0 |
| WO-010 | Windows | process/session/module catalog, policy + cleanup and resolve refs | M00, fixture | G1 |
| WO-020 | Windows | picker and UIA inspect, window-only / expiry / DPI | M01 | G1 |
| WO-030 | Windows | read-only backend and region metadata, HEX view model port | M01 | G1 |
| WO-040-A | Data | comparator and scan engine with fake provider | M00, M03 contract | G1 |
| WO-040-B | Data | live fixture integration, pagination/cancel/cap | M03 real | G1 |
| WO-050 | Data | watch scheduler/load/save port + stale/age | M03, M12 port | G1 |
| WO-120-A | Storage | project schema V1, JSON/CSV export, redaction, reopen offline | M00 | G1 |
| WO-140-A | UX | approved UI prototype + all screen states, V1 services wired | M00, mock modules | G1 |
| WO-015-B | QA | V1 E2E, security test, benchmarks, release evidence | all V1 | G1 |
| WO-060 | Offline | snapshot format, capture/import/diff, manifest integrity | M03, M12 | G2 |
| WO-070 | Offline | struct schema interpreter & manual path validation | M06 | G2 |
| WO-080 | Binary | Iced decoding, pattern view, bounded valid-byte input | M03/M06 | G2 |
| WO-090 | Binary | PE/symbol/static import, external Ghidra optional | M08, M12 | G2 |
| WO-100 | Obs | TraceEvent fixture/provider capability, timeline event source | M00/M01 | G2 |
| WO-110 | Obs | marker/evidence correlation, stage and validation workflow | M02/05/06/08/10/12 | G2 |
| WO-120-B | Storage | migrations/events/structures/evidence, AI export, hash/retention | M06/10 contracts | G2 |
| WO-140-B | UX | V2 screens + offline and limited status | V2 mocks then real | G2 |
| WO-015-C | QA | V2 E2E including custom canvas & mismatch tests | all V2 | G2 |
| WO-130 | QA automation | fixture-only bridge, rules/dry-run/replay, logs | M12, M15 | G3 |
| WO-140-C | UX | QA screen, scope & stop | M13 | G3 |
| WO-015-D | QA | V3 verification, security/release review | all V3 | G3 |
| WO-160-A | G10 | provider contracts RFC, adapter mocks, secret profile and connection service | M00 | G4 |
| WO-160-B | G10 | OpenAI/Claude/Gemini/Grok/Muse transport POC, capabilities, consent/budgets, mock tests; live only with keys | M00/M12 | G4 |
| WO-160-C | G10 | evidence context, normalized AI report, tool broker/compare/debug plans | M06–12 ports, M16-A/B | G4 |
| WO-160-D | G10 | optional Codex isolated agent runner, diff/guard; G08 owns screens | M16-A/C, G00 guard | G4 |
| WO-120-C | G06 | AI report persistence and export references via approved port | M16 contracts | G4 |
| WO-140-D | G08 | shell nav for M16 feature routes, theme and integration | M16 mocks/real | G4 |
| WO-015-E | G09 | independent AI/governance tests, scope/DI/route/consent/security | M16 | G4 |

## 4. Parallel work example (4 agents)
Wave 0: Lead contracts/package POC, QA fixture; remaining agents prepare design review/mock tests (no public changes before freeze).
Wave 1A: Windows M01/03; Data M04 fake implementation; Storage M12-A; UX M14 mock. Lead reviews. QA tests fixture as soon as ready.
Wave 1B: Windows M02; Data M04 integration/M05; Storage export; UX wire V1. QA runs G1.
Wave 2: Offline M06/07; Binary M08/09; Obs M10/11; Storage/UX extend as interfaces arrive. Sequence dependent integration.
Wave 3: Automation QA M13 fixture/API only, UX, QA, Lead review.
Wave 4: G10 M16 mock/transport/evidence/optional agent in isolated worktrees; G06 report persistence; G08 shell integration. G09 validates; UI feature screen ownership follows registry.
Rủi ro nếu cho nhiều AI cùng sửa contracts và app shell: tránh bằng ownership + PR freeze. Chỉ một integrator merge. UI luôn do G08 chỉnh; module owners chỉ service/data.

## 5. Prompt giao việc cho AI (copy nguyên khối và thay placeholders)
Bạn là AI được chủ dự án giao **[Gxx / WO-xxx / Mxx]**. Không tự chọn hoặc đổi nhóm. Đọc registry và group card trước tiên. Bạn chịu trách nhiệm trong dự án Game Memory Studio.
Đọc trước README.md, AGENTS.md, docs/01_PRODUCT_SPEC.md, docs/02_ARCHITECTURE.md, docs/03_LIBRARY_CATALOG.md, contracts/01_CONTRACTS.md, module card tại [file], docs/08_TESTS_RELEASE.md, work-orders/02_TASK_TEMPLATE.md. Confirm contract version/commit và ownership.
Mục tiêu: implement CHỈ [feature IDs, output].
Chỉ sửa path giao trong ticket ∩ group registry. Không mở rộng scope; chỉ phân tích đọc trên fixture/target được cấp quyền. Không sửa module khác, không ghi bộ nhớ, không vượt bảo vệ, không chạy thao tác bên ngoài scope. Hãy báo thiếu permission/unsupported.
1) Trước code: tóm tắt bản chất module, dependency, input/output, state machine, trường hợp lỗi/cancel/dispose, test matrix và đề xuất package chính xác (verify docs/license). Nếu interface thiếu, lập RFC, không tự đổi.
2) Tạo branch/worktree riêng. Viết test/fake trước, implement theo contract. Public contract không đổi nếu chưa duyệt.
3) Chạy build/test thực tế với đúng môi trường. Không giả PASS. Ghi lệnh đã chạy, output, commit, platform.
4) Bàn giao theo template: diff, features, test results, benchmark nếu có, API examples, limitations, package/version/license, integration changes requested. 
5) Đợi review trước merge. Nếu phát hiện issue liên module, tạo issue với reproduction và đề xuất, không tự sửa module kia.
Tiêu chí nghiệm thu: [test IDs], build clean, no scope violation, no resource leaks, handoff đầy đủ.

## V1.3 work orders (fixed group; pending assignment)
| WO | Group | Requirement |
|---|---|---|
| WO-000-B | G00 | freeze HoverObservation, Trial and Capture contracts/IDs |
| WO-020-B | G01 | authorized cursor/UIA and hotkey lifecycle, optional capture provider POC |
| WO-040-C | G02 | bounded trial records, exact expected delta/value and control, immutable history |
| WO-110-B | G05 | evidence link tiers, independent validation |
| WO-120-D | G06 | capture frozen view and source manifest/local export, redaction |
| WO-140-E | G08 | HUD compact/expanded/pinned, synchronized inspector + verification UI, no raw native reads |
| WO-015-F | G09 | fixture oracle, DPI/overlay/coverage/privacy tests |
| WO-160-E | G10 | optional review approved local capture via existing consent gateway |
Do not start feature work until G00 accepts contracts. Existing routes reserved and visual owner G08.
