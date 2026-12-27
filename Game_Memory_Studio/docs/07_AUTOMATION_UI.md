# 08 — Module cards M13/M14
## M13 — Authorized Automation QA Bridge (V3)
**Purpose:** GMS làm công cụ phân tích; dự án kiểm thử tự động dùng dữ liệu đã xác nhận độc lập. Không xây auto can thiệp game online hoặc bypass. Tự động hóa trên game/app của chính người dùng, simulator hoặc API test do chủ sở hữu cấp quyền.
**Depends:** M00/M12 emitted evidence, M15 fixture. **Port:** ITestBridge.
### F130.1 Semantic state adapter
Map approved field IDs từ evidence hoặc fixture API thành semantic snapshot, ví dụ DemoCharacter { health, energy, zone, status, position } dùng dữ liệu giả lập. Mọi field có value?, observedAt, age, status Valid/Unknown/Stale, provenance and schemaVersion. Không hardcode địa chỉ game, không nhận pointer raw trong action executor. Nếu field chưa verified, stale hoặc version mismatch → không phát action. Field name do user định nghĩa; mapping chỉ có nghĩa trong project.
### F130.2 Rule authoring (QA)
Rule dạng declarative condition + approved fixture command, không eval/executable arbitrary code. Form: input fields, predicate (equals/range/change), required freshness, action from fixture API enum, cooldown, max runs, timeout, expected observable outcome. Validate trước khi chạy. Dry-run record proposed intent, no side effects. Simulator replay from deterministic evidence timeline.
### F130.3 State machine and safety
Idle → Validation → DryRun → Ready → Running → Paused/Stopping → Completed/Failed. Running requires valid API scope & explicit start. Each tick verifies session/identity, freshness and quota; action limit default 1 per second in fixture, configurable within approved scope; no action on unknown state. Commands idempotency key; no infinite retries, default retry 0 unless approved idempotent. Deadline and stop cancel pending work; if action already acknowledged, preserve record and stop subsequent. No auto restart on crash/target exit.
### F130.4 Integration
Fixture exposes a documented local test API with explicit test-only flag and allow-listed commands e.g. SetDemoScenario, AdvanceSimulation, Reset. Real authorized integrations only via documented API/plugin permission, reviewed separately. No Win32 input emulation to third-party game, no memory writes, no packet manipulation. M13 receives semantic values and action intent, never process handles.
### F130.5 Replay and execution log
Show rule, observation refs, action proposed/executed/suppressed, time, reason, fixture response, expected/observed outcome. Export run report for QA; no hidden actions. Control panel Dry Run, Start Fixture Test, Pause, Stop, reset run view.
### Tests
T130 dry run zero effects; T131 stale/unknown scope deny; T132 state machine deterministic replay; T133 action cap, timeout, stop; T134 invalid command rejected; T135 version mismatch suppress; T136 fixture-only positive integration; T137 no raw-memory or process-write dependency.
### Consumer contract
External QA project consumes bundle/schema and/or explicitly negotiated local fixture API. No need reference Gms.Infrastructure.Windows. GMS exports data; consuming automation is a separate project and must declare authorization, action scope and tests.

## M14 — WPF App Shell and UX (G08)
**Depends:** M00 ports; implementation mocks first. **Deps:** WPF, CommunityToolkit.Mvvm, AvalonEdit optional. FINAL: G08 owns shell/shared theme AND all 22 screen XAML/VM/presenter adapter under Gms.Presentation.Pages. Feature owners only data/service implementations. G08 verifies visual integration. G00 owns Gms.Bootstrap and route manifest, not G08.
### 1. Design language
Original layout, dark/light high contrast, no copy interface of Cheat Engine/ProcMon. Desktop-first 1440×900 design; scalable at 125–200% DPI; minimum window 1000×650; small screen uses collapsible side panels. Monospace for hex/addresses, sans-serif for text. Virtualized tables. Vietnamese UI resources optional English keys; internal code/comment identifiers English. 
### 2. Shell layout
Top command bar: Project (New/Open/Save), Target (Pick Window/Choose Process/Detach), global Jobs, Settings. Attach disabled until selected scope verified. Main left navigation: Overview, Memory Scan, Memory Map/HEX, Watch, Snapshots, Structures, ASM/Static, Events, Correlation, Evidence, QA Test, AI Providers, AI Workspace, AI Review, Debug Agent. Sections not delivered disabled with actual release label, not fake functionality. Content region split workspace/view-detail; right evidence inspector dock/collapsible. Bottom status: project, source provider, PID/session state, architecture, job/progress, errors, export notices. No automatic attach on launch.
### 3. Screen specs
| Screen | Primary panel/controls | Interaction & state |
|---|---|---|
| Overview | target metadata, capability checklist, recent jobs, project actions | click row opens relevant screen; no random live metric |
| Choose Process | search, columns, Refresh, Inspect, Attach | preview scope/identity; unknown/inaccessible label |
| Picker | overlay, selected HWND/UIA, Create Marker | Escape cancels, Confirm fixes point; not ASM by itself |
| Memory Map | address/size/protection/type/read status, filters | double-click valid region opens HEX at ref |
| HEX | jump address, 16-byte rows, ASCII, type interpretations, copy, bookmark | holes ??; stale warning; numeric/text formatting |
| Scan | mode, value type, compare ops, scope, budgets, alignment, First/Next/New/Cancel | progress bar only when denominator known; page results; Next requires baseline; pin to watch |
| Watch | add/remove/group, pause, interval, value/age/status, graph | unknown dash; no freeze/write; show source |
| Snapshots | list, Capture/Import, Diff selector, coverage | quota preview; offline banner; incompatible paths warning |
| Structures | schema fields, typed preview, version, compare | explicit invalid row; manual add evidence; no auto infer all fields |
| ASM | decode start, mode, format, address/RVA/raw bytes/mnemonic, symbol pane | read-only, invalid bytes and speculative boundary |
| Static | select authorized local binary, fingerprint, functions/symbols/import status | external tool availability and timeout |
| Events | start/stop, provider capability, filters, timeline/event detail | dropped counter; pause display distinct capture stop |
| Correlation | selected UI, marker/time controls, related obs/claims | insufficient evidence visible; tests vs hypotheses |
| Evidence | stage, provenance, refs, notes, export | redact preview, verify only with supporting evidence |
| QA Test | fixture/replay selection, rule form, Dry Run/Start/Stop/log | invalid stale state suppresses execution |
| Settings | budgets, retention, log level, language, offline mode | validate config; no hidden privileged settings |
### 4. Interaction rules
- Every screen states: NotConnected/Offline/Loading/Ready/Empty/Error/Partial/Stale/Cancelled, not all applicable. Each state has label + reason, recovery actions. Disabled action tooltip says why.
- No long work on UI dispatcher; data batches dispatched throttled. User can navigate during scan; global job stays visible. Closing project prompts dirty/save/stop active job. On close cancel tasks and dispose backend.
- Double click row drill down instead of hidden action. Context menu only safe read/copy/pin/export. Keyboard Ctrl+O/S, Escape cancel picker, Ctrl+F local list; shortcuts should not affect target application. 
- Numeric validation inline, disabled run for invalid parameters; localization decimals must parse using selected culture then canonical internally. Address entry accepts hex, normalize, validate architecture. Large table uses paging/virtualization, no unnecessary full ObservableCollection copies.
- Accessibility: no color-only states, ARIA-equivalent WPF AutomationProperties, tab order, contrast, readable at 150% DPI. Overlay per monitor physical point.
### 5. Interface ownership
App shell consumes only viewmodels/application services, no direct DllImport/SQLite/ETW/decoder. Independent fake provider preview data clearly labelled. G08 registers all page factories using contracts; G00 composition root registers modules. M14 all visuals and feature page adapters; route manifest docs/11. 
### Tests
T140 navigate all supported screens and feature gating; T141 fake data workflow; T142 long job responsiveness/cancel; T143 accessibility/DPI & Vietnamese labels; T144 missing/disconnected status; T145 paging 100k mock candidates no full materialization; T146 save/close active jobs; T147 authorized UI flow no click-to-ASM false guarantee. Additional route/DI tests by G09; AI screen tests T160–T175 as relevant.
