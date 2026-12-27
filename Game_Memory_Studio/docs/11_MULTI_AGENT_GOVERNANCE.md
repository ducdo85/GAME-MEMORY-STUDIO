# 14 — Governance: chia nhóm cố định và ghép code/UI (FINAL)
**Tài liệu này + governance/group-registry.json là chuẩn ownership FINAL, ưu tiên hơn bất kỳ mô tả v1.0 cũ nào.**
## FINAL binding freeze
G08 sole visual owner of all pages, not only shell. ui-starter is designed reference; feature groups implement logic/data only; G00 freezes route/control IDs and typed contracts; G08 handles VM/adapters and layout. See docs/12_UI_FREEZE.md.
## 1. Quy tắc phân nhóm bắt buộc
G00–G10 là mã nhóm kỹ thuật, độc lập hãng/model. Mỗi module có đúng 1 owner group. Mỗi public type, service, command, event, config key, database migration, route, UI slot có đúng 1 owner. AI nhận full project để đọc nhưng chỉ sửa allow-list của group/ticket. Không tự chia nhóm, tự claim, đổi ID, giao chéo việc khác. Ví dụ GPT làm G02, Claude review G02, Gemini làm G04: review chỉ nhận xét, không sửa file G02. AI có thể thay thế người khác trong cùng group theo quyết định chủ dự án; group ID không đổi.
| Group | Role | Module | Scope |
|---|---|---|---|
| G00 | Chief Architect / Integrator | M00 | contracts, composition, CI, registry, public API, merge/release |
| G01 | Windows | M01–M03 | process/session, picker, native read-only API, region, HEX |
| G02 | Scanner | M04–M05 | typed scan/watches, data engine |
| G03 | Offline data | M06–M07 | snapshots, structures, offline pointer candidate explorer |
| G04 | Binary | M08–M09 | disassembly, static import/symbols |
| G05 | Observability | M10–M11 | ETW events, evidence correlation |
| G06 | Persistence | M12 | SQLite/project, export; DB migrations duy nhất |
| G07 | Automation QA | M13 | fixture API/replay/rules, approved automation |
| G08 | UI Shell | M14 | app shell, unified theme, all 22 pages, navigation/layout, UX integration |
| G09 | Independent QA | M15 | fixture, E2E, perf/security QA |
| G10 | AI Integration | M16 | providers, credentials, tools/reports/debug agent, own UI |
All roles read AGENTS.md, docs, contracts, registry, agents/Gxx.md. G00 alone updates registry and central contracts (approved RFC); no feature code outside assigned scope. G09 tests all but only writes owned fixtures/integration tests, no repair other owners.

## 2. Source of truth / launch procedure
1. Product owner/Lead assigns e.g. "Bạn là G02, làm WO-040-A". Registry maps modules + owned roots/files + routes. AI acknowledges exact group/task, reads card, returns planned changed paths and expected tests. No assignment → stop and ask; **no self-select**.
2. Coordinator creates ticket from governance/assignment.template.json: groupId, workOrderId, base commit, contractHash, branch, allowed path subset, status Assigned, assignedBy, reviewer. One active writer per ticket/owned path; lead issues lock/lease in central tracker. Review-only ticket can't write. Offline handoff: coordinator explicitly reserves ticket and confirms base, one owner diff at a time.
3. G00 creates actual code skeleton then freezes contracts (main commit + API baseline/hash + route manifest). Markdown design is not executable C# contract until G00 implements and freezes it. Freeze before parallel code.
4. Each writer separate branch/worktree (feature/G02/WO-040-A); do not edit shared working directory. Read entire project; write scope ticket ∩ group registry. Shared contracts, package versions, .sln, DI root, registry, migrations only owners.
5. Local guard scripts/check_scope.py checks changed-file list from git base comparison; inspect dirty/staged/untracked, rename both old/new, symlink escape. CI runs guard against *trusted base registry + coordinator-issued ticket*, not agent's mutated copy. GitHub CODEOWNERS/branch review required if supported. Validator checks paths and ownership, is not an authorization sandbox.
6. Owner writes tests under tests/Gms.UnitTests.Mxx; G09 independent integration. Handoff contains diff/commit, contract hash, test IDs/results, package RFC, UI actual screenshots where available, limitations.
7. G00 integrates in dependency order on integration branch. G09 tests, G08 verifies visual/navigation. Main protected; only approved integrator merges. Contract changes require new version and rebase impacted groups.

## 3. Naming rules — avoid collisions
Do not globally prefix every local variable/function; C# namespaces and accessibility are proper scopes.
| Item | Convention | Owner |
|---|---|---|
| Assembly | Gms.Features.Scanner / Gms.Infrastructure.Ai / Gms.Presentation.M04 | group registry |
| Public contract namespace | Gms.Contracts.<Domain> e.g. Memory, Scanner, Ai | G00 |
| Feature namespace | Gms.Features.<Domain>.<Subarea> | owner |
| Native namespace | Gms.Infrastructure.Windows.<Subarea> | G01 |
| Presentation | Gms.Presentation.Pages.Mxx.Views / .ViewModels / .Resources | G08 |
| Public interface | single port IMemoryReader, IScanService | G00 contract, implementation owner |
| Implementations | WindowsMemoryReader, SnapshotMemoryReader; internal/sealed default | implementation owner |
| DTO | canonical ReadRequest, ReadBlock, ScanRequest; only one shared type | G00 |
| Private field/locals | _camelCase/camelCase; PascalCase methods Async suffix | local scope |
| Events/tool IDs | gms.m04.scan.completed / gms.m16.debug.plan | registry, one producer |
| Config path | Gms:M04:Scan:MaxBytes / Gms:M16:Ai:MaxCalls | module scope |
| WPF | x:Class Gms.Presentation.M04.Views.ScanPage; resource Gms.M04.ScanAccent | module UI owner |
| Route | gms.m04.scanner | route registry |
| DB migration | sequential, M12 owner only | G06 |
| Error | shared ErrorCode enum; module detail M04_... | G00 |
No duplicate utility functions; request RFC for shared helper. No two definitions of ProcessInfo or MemoryAddress; use TargetIdentity/AddressRef. Public API in Contracts; do not reference concrete other features.
Example G02 calls IMemoryReader.ReadAsync with ReadRequest and Result<ReadBlock>. It does **not** define own ReadProcessMemory, memory DTO or handle. G01 owns live Win32 reader; G03 offline reader implements same port and selected by provider key, not conflicting registration. G10 queries approved data via ports.

## 4. Compose and DI
- Gms.Contracts (core) and Gms.Presentation.Contracts are owned G00. Presentation may depend WPF types; core never depends WPF.
- Each feature group owns assembly and unique private registration AddMxx. Central Gms.Bootstrap G00 calls registrations explicitly; check single unkeyed or uniquely keyed implementation. No auto-import arbitrary plugins. Gms.App G08 calls bootstrap, does not edit root registrations.
- Feature A references Contracts/sanctioned port only, not concrete feature B. Package lock G00. Event envelope immutable; producer one module per event. 
- API baseline hash, schema versions, IDs fixed. RFC includes public API diff, affected groups, reasons/compatibility/migration/tests; G00 publishes new baseline after owner approval. Unapproved API change blocks merge.

## 5. UI unified, separate owners
G08 owns shell, theme, common controls/styles, sidebar, toolbar, global Jobs/Settings/Status, dialogs, startup integration, design review. G08 owns all specific screens in src/Gms.Presentation.Pages/ with ViewModels and approved adapter resource dictionaries. Feature groups own logic/services only. No feature group edits App.xaml, MainWindow, global menus, shared theme or central route list.
- Shell regions MainContent, InspectorPanel optional, status notification via typed service. G08 registers view factory + ViewModel via frozen presentation contract. Route manifest governance/ui-routes.json declares routeId, moduleId, labelKey, order, requiredCapabilities; central owner G00, navigation owner G08. G08 registers visuals for declared routes, semantic service owner remains module group. Duplicate route/missing factory fails integration, or intentionally disabled with reason.
- Cross-navigation INavigationService.NavigateAsync(routeId, typed navigation request) with session/evidence refs, not instantiating other module's view. M04 candidate → gms.m03.hex with AddressRef; M05 watch via port; M16 evidence to workspace. 
- x:Class namespace, resource key module prefix; local x:Name OK, shared theme defined once. Module resources must not overwrite global keys. No direct HTTP/PInvoke/SQLite from VM.
- States Empty/Loading/Ready/Partial/Stale/Error/Cancelled/NotSupported/NotConnected. Active session from ISessionManager; jobs from common service; confirmation, toast, dialogs via shell. Mock data clearly Demo and never production default.
- Tests: unique route IDs, page factory DI resolution or explicitly disabled, cross-nav payload matches type, theme no conflicts, layout/DPI keyboard, no false live status. G08/G09 test actual Windows; no fake PASS.

## 6. Integration gates
G-0: ticket assigned, group/WO ownership, no duplicate writer lease.
G-1: diff scope incl dirty/untracked/rename old+new; symlink boundary review; trusted CI.
G-2: API baseline hash, dependency graph, unique routes/events/tools/config/DI, build and package lock.
G-3: module unit tests + independent fixture tests, UI smoke, cancel/partial/stale.
G-4: review owner + integrator, secret/license/scope checks.
G-5: merge dependency order, retest, publish handoff. Failure blocks merge or isolated revert.
CODEOWNERS helps with review but isn't a security sandbox. Local guard not substitute for filesystem permissions, trusted CI/checks, reviewer approvals. Git conflicts aren't only collisions; contract semantically incompatible, double DI registrations, duplicate route and wire fields also fail tests.
Official CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners

## 7. Ready-to-use command
"Bạn là G02, thực hiện WO-040-A. Đọc toàn bộ dự án nhưng chỉ sửa phạm vi G02 theo group-registry.json và assignment được cấp. Không tự đổi nhóm, không tự viết lại shared contracts hoặc UI shell. Trước khi viết, xác nhận module M04/M05, contract version/base commit, owned paths, feature IDs và test IDs. Nếu dependency chưa có, dùng mock port hoặc báo BLOCKED/RFC. Bàn giao diff + báo cáo build/test, không merge main."
Cùng prompt thay Gxx/WO-xxx; agents/Gxx.md riêng phạm vi.
