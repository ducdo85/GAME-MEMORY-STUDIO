# 02 — Kiến trúc hệ thống
## 0. FINAL UI ownership
G08 sở hữu Gms.App, Gms.Presentation.Shared, Gms.Presentation.Pages (tất cả feature pages) và UI starter. Domain groups không viết UI; G00 sở hữu Contracts/bootstrap/route. G08 maps typed ports to fixed control IDs. Xem docs/12_UI_FREEZE.md và ui-starter/design.
### Baseline project boundaries
Registry governance/group-registry.json là danh mục project roots và ownership chuẩn. 11 nhóm, 17 module. G00 = Gms.Bootstrap composition + Contracts + Presentation.Contracts; G08 = Gms.App shell/Gms.Presentation.Shared/Gms.Presentation.Pages (all XAML and VMs/adapters). G06 owns storage migrations; G09 owns fixtures/integration tests; feature owners own tests/Gms.UnitTests.Mxx. M16 G10 owns Gms.Features.Ai and Gms.Infrastructure.Ai ONLY; M16 presentation is owned by G08 in Gms.Presentation.Pages. AI adapters optional, only consume approved export/evidence through ports, no raw process handles. See docs/10–11 and registry. Prior diagram/physical tree is baseline overview; registry is authoritative exact paths.
## 1. Quyết định nền tảng
- Host: Windows 11 x64, .NET 10 LTS, C# WPF, MVVM, x64 process. Core net10.0; Infrastructure.Win và App net10.0-windows. Target x86/x64; không hỗ trợ ARM64 ở release đầu.
- Kiến trúc host x64 để không bị thiếu khả năng biểu diễn địa chỉ x64; con trỏ của target x86 vẫn là 4 byte. Dữ liệu address là ulong, không dùng int hoặc IntPtr làm storage model.
- Không cần viết C++ engine ban đầu. Đo bottleneck thật trước khi cân nhắc native code. Native module là quyết định ADR sau benchmark, không thay đổi public contract.
- Modular monolith in-process v1; không microservice trừ external Ghidra subprocess. UI không biết Win32 handles.

## 2. Sơ đồ dependency (mũi tên: phụ thuộc)
```mermaid
flowchart TD
  App[WPF App / Composition root] --> Modules[Feature viewmodels + Application services]
  Modules --> C[Contracts & domain]
  Modules --> Ports[Interfaces / ports]
  W[Infrastructure.Windows] --> Ports
  Store[Infrastructure.Storage] --> Ports
  Obs[Offline & fixture provider] --> Ports
  Dec[Decoder / static adapter] --> Ports
  Events[ETW adapter] --> Ports
  Ports --> C
  Harness[Test Harness] --> C
  Harness --> Ports
  Ghidra[External static analysis] --> Dec
```

Hệ thống gồm 2 đường:
- Live Authorized: Target Selector → policy → session → read-only backend → scan/inspect/watch → evidence.
- Offline: import fixture/snapshot/binary được phép → offline backend → cùng scanner, decoder, structure và UI. Không cần handle process.
- Event source độc lập, timestamp dùng hệ thời gian chung; không suy ra quan hệ nhân quả từ trùng thời điểm.

## 3. Cấu trúc repository đề xuất
```text
Gms/
  AGENTS.md
  README.md
  Gms.sln
  global.json
  Directory.Build.props
  Directory.Packages.props
  NuGet.Config
  docs/adr/
  docs/modules/
  src/
    Gms.Contracts/                 # M00, DTO/interface/error
    Gms.Application/               # M00 orchestration, jobs, authorization, event hub
    Gms.Infrastructure.Windows/    # M01/M02/M03, Win32 bindings allow-list
    Gms.Features.Target/            # M01
    Gms.Features.Picker/            # M02
    Gms.Features.Memory/            # M03
    Gms.Features.Scanner/          # M04
    Gms.Features.Watch/            # M05
    Gms.Features.Snapshot/         # M06
    Gms.Features.Structure/        # M07
    Gms.Features.Disassembly/      # M08
    Gms.Features.StaticAnalysis/   # M09
    Gms.Features.Events/           # M10
    Gms.Features.Correlation/      # M11
    Gms.Infrastructure.Storage/    # M12 SQLite/migrations/artifacts
    Gms.Features.Export/           # M12
    Gms.Features.TestBridge/       # M13
    Gms.App/                       # M14 G08 WPF shell
    Gms.Bootstrap/                 # M00 G00 composition root
    Gms.Presentation.Contracts/    # M00 G00 UI ports
    Gms.Presentation.Shared/       # M14 G08 shared theme
    Gms.Presentation.Pages/        # G08 all feature XAML/VM/adapters
    Gms.Features.Ai/               # M16 G10 orchestration
    Gms.Infrastructure.Ai/         # M16 G10 provider adapters/secret store
  fixtures/
    Gms.TestTarget/                # M15 own x86/x64 demo
    Gms.FixtureData/               # seeded data, symbol map, event logs
    Gms.FakeBackend/
  tests/
    Gms.ContractTests/
    Gms.UnitTests.<Module>/
    Gms.WindowsIntegrationTests/
    Gms.EndToEndTests/
    Gms.Benchmarks/
  scripts/
  licenses/
```
M00 tạo project skeleton; module owner chỉ chỉnh project mình. M15 owns fixture/integration suites; module owners write tests/Gms.UnitTests.Mxx. M14 all visuals and typed UI adapters; global DI owned by M00 Gms.Bootstrap. Có thể gộp physical project nếu quá nhỏ, nhưng giữ namespace/module boundary.

## 4. Session và policy
Identity: SessionId GUID + PID + process creation time + executable identity; PID không là định danh duy nhất. Policy cấp quyền cho *một target và scope* dựa trên user confirmation, test target allow-list và OS permissions. Handle không bao giờ serialize. Target exit/access revoked → cancel session CTS; scheduler dừng tasks; Watch rows chuyển Stale; không retry vô hạn.
State: Idle → Selecting → Authorizing → Attached → Detaching → Closed. Có Failed từ Authorizing/Attached; Exited từ Attached; retry là session mới. Offline session: Loaded → Active → Closed.
Permission boundary: backend chỉ request quyền truy vấn/đọc cần thiết; deny on protected/unapproved targets; không auto elevation. Event provider khác session có thể cần permission hợp lệ, UI chỉ báo unavailable.
Data flow: ViewModel → Application command → operation context/cancellation → service → port → adapter → Result → UI dispatcher. UI nhận immutable batches qua bounded Channel; export stream không khóa UI.

## 5. Jobs và resource budget
- Job states Queued/Running/Cancelling/Completed/Cancelled/Failed. JobId GUID; cancellation cooperative.
- 1 scan active trên một session; 1 capture active; ETW có thể song song; watch throttle trong scan; read requests có giới hạn concurrency. Không giữ buffer large vô hạn. Snapshot/chunk buffers dùng ArrayPool khi phù hợp, luôn trả khi dispose; không chuyển buffer có thể bị tái sử dụng sang UI.
- Watch default 500 ms với max 200 rows active; user tune tùy thiết bị; adaptive backoff khi lỗi/cpu budget. Scan chunk proposal 1 MiB, tối đa 512 MiB bytes/read plan mặc định; giới hạn configurable rõ ràng. Preview plan trước tăng hạn mức.
- Event queue bounded 50.000; log dropped count, preserve gap marker. Không dùng collection UI trực tiếp cho mọi event; batches UI khoảng 100–250 ms.
- Project disk quota mặc định 2 GiB; không tự xóa snapshot được pin; báo quota. Retention events 7 ngày mặc định, có cấu hình.
- UI không reuse candidate khi target session ID mismatch. Every request/result includes session.
- Clock: UTC ISO 8601 cho storage + monotonic timestamp/ticks cho ordering nội phiên, không so monotonic giữa máy/phiên nếu chưa calibrate.

## 6. Storage / project format
Project local directory:
```text
MyProject.gmsproj/
  project.json
  project.sqlite
  artifacts/
    snapshot-<id>.bin
    etl-<id>.etl
    import-<id>.json
  exports/
  logs/
```
SQLite metadata, bookmarks, scan jobs, evidence, indexes, artifact references. Raw snapshot không lưu vào SQLite mặc định; file chunk với offset metadata, manifest + SHA-256. DB migrations forward-only có version, transaction và backup trước nâng cấp. Relative paths kiểm tra path traversal; import giới hạn kích thước và schema validate; không chạy script từ bundle. Safe atomic write temp+rename; recover orphan artifact bằng cleanup preview. Không đưa executable target vào project/export nếu không có yêu cầu và quyền sử dụng.

## 7. Observability & security
Structured log: timestamp, level, eventId, module, jobId, sessionId, short error code; default không raw bytes/address absolute hoặc sensitive paths; debug export có confirm. Telemetry không gửi Internet. HTTP out chỉ khi user chọn nguồn hợp lệ (static/symbol hoặc M16 AI provider với outbound preview/consent). Offline mặc định; key secret store, no secret in log.
Audit: authorize, attach/detach, snapshot capture, export, replay, deny. Không ghi credential. Export CSV escape công thức = + - @ khi mở Excel; JSON preserve data typed.
Project permissions theo account; sanitize file names, no shell interpolation; external process timeout, arguments array, validate file paths, disable arbitrary plugins/scripts. Update signed package nếu sau này có updater; V1 manual.
