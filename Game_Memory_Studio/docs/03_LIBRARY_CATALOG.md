# 03 — Danh mục công nghệ, thư viện miễn phí
Nguồn được đối chiếu 27/12/2026. Không dùng từ "miễn phí" thay cho quyền phân phối: package và transitives phải được rà soát ở phiên bản khóa. Cột license là license upstream chính được xác minh cho các gói chính, không thay legal review của một bản phát hành.
## 1. Stack chính
| Lớp | Package/tool cụ thể | License/chính sách | Module & cách dùng | Lý do |
|---|---|---|---|---|
| Runtime | .NET SDK 10 LTS | chủ yếu MIT trong .NET OSS; xem notices runtime | M00: global.json & net10.0, Windows app net10.0-windows | LTS [S01], managed code, support x64 |
| UI | WPF (Microsoft.NET.Sdk, UseWPF=true) | MIT upstream | M14: MVVM, DataGrid virtualization, tabs/panes | Windows-native, không cần webview |
| MVVM | CommunityToolkit.Mvvm | MIT | M14: ObservableObject, RelayCommand/AsyncRelayCommand | ít boilerplate; không chứa nghiệp vụ |
| Win32 binding | Microsoft.Windows.CsWin32 (build-time) | MIT | M01–03, chỉ generate APIs allow-list | strong types, SafeHandle; giảm sai P/Invoke [S03] |
| API Windows | Win32 SDK/kernel32/user32/psapi | thành phần Windows; tuân thủ license SDK/OS, không redistrib DLL hệ thống | process/window/memory query/read | không cần driver custom |
| UI inspector | FlaUI.Core, FlaUI.UIA3 | MIT upstream | M02: accessibility tree, element-from-point, property cache; timeout | bọc UIA, không đảm bảo custom draw [S06] |
| Disassembler | Iced (NuGet; namespace Iced.Intel) | MIT | M08: decoder + formatter x86/x64, instruction metadata | thuần C#, không native dependency [S07] |
| Editor | AvalonEdit | MIT | M08/M14: rich text & ASM listing optional, read-only | ưu tiên DataGrid virtualized cho listing lớn |
| Event tracing | Microsoft.Diagnostics.Tracing.TraceEvent | MIT | M10: ETW sessions, parse ETL/realtime, provider-specific adapters | có parser và session [S08]; không parity ProcMon |
| Static PE | System.Reflection.Metadata (PEReader), .NET BCL | .NET upstream MIT | M09: đọc PE headers, section, metadata; verify range | tránh tự viết parser PE hoặc load/execute file |
| Symbols | DbgHelp system API | thành phần Windows, chính sách SDK/OS riêng | M09: resolve symbol offline, serialized calls, optional | xử lý PDB/symbol; không re-implement; [S10] |
| Static decompiler | Ghidra (external CLI/headless) | Apache-2.0 upstream + kiểm notices phụ thuộc | M09 V3: import file được quyền, export structured results | miễn phí/OSS, headless [S11] |
| Storage | Microsoft.Data.Sqlite | MIT upstream, kiểm license SQLite/native provider | M12: SQLite metadata, migration, prepared statements | ít dependency, không cần EF Core để lưu metadata |
| JSON | System.Text.Json (.NET BCL) | .NET OSS | M00/M12/13: DTO, serialization, JSONL | không thêm Newtonsoft nếu không cần |
| Concurrency | System.Threading.Channels, ArrayPool, Tasks, CancellationToken (.NET BCL) | .NET OSS | Scheduler, event pipeline, bounded queues | không cần RX bắt buộc |
| Hash/time | System.Security.Cryptography SHA256, Stopwatch, TimeProvider (.NET BCL) | .NET OSS | M00/06/09/12 | integrity, clock abstraction |
| Logging | Microsoft.Extensions.Logging + Serilog optional | .NET upstream MIT; Serilog Apache-2.0 | M00: structured log; kiểm từng sink | decouple log impl khỏi feature |
| DI | Microsoft.Extensions.DependencyInjection | .NET OSS | M00: composition root | constructor DI, test-friendly |
| Tests | xunit.v3 (kiểm runner tương thích), Microsoft.NET.Test.Sdk nếu dùng VSTest | xUnit Apache-2.0; SDK kiểm package | M15: unit/integration, fixture | independent repeatable test |
| Benchmark | BenchmarkDotNet | MIT | M15: decoder, snapshot scan, render batch | có metrics, reproducibility |

**Không thêm mọi thư viện cùng lúc.** M00 chốt baseline: BCL + toolkit + Win32 bindings + xUnit; thêm library khi module tương ứng đến POC. Tại giai đoạn POC kiểm NuGet IDs chính xác, release tương thích, license file, runtime ID, x86/x64, advisory và dependency tree; lưu package lock. Không chọn version từ suy đoán.

## 2. Tùy chọn / không chọn
| Công cụ | Công dụng | Quyết định |
|---|---|---|
| Process Monitor (Sysinternals) | đối chiếu loại event | chỉ reference chức năng, không tích hợp/phân phối binary mặc định; ProcMon có khả năng quan sát sâu hơn ETW adapter [S12] |
| Cheat Engine | concept memory search/watch | không fork/copy UI/code; thiết kế module nguyên bản; không dùng driver hay tính năng ghi |
| ReClass.NET | tham khảo concept typed structure | không nhập code hoặc phụ thuộc trước khi duyệt license |
| x64dbg/WinDbg | tham khảo khái niệm ASM/symbol | không tích hợp debugger live ở V1/V2; không attach để dừng/inject target |
| Capstone/Zydis | thư viện native decoder | thay Iced chỉ nếu có yêu cầu kiến trúc/benchmark; kiểm binding và license cụ thể |
| Binary Ninja | tích hợp static optional của người dùng | thương mại; không giả định miễn phí, chỉ import output do người dùng có quyền xuất |
| Sysinternals / Windows SDK inspection tools | đối chiếu fixture | dùng độc lập; không bundle trái điều khoản |
| OCR/OpenCV | optional visual labels | không phải dependency v1. OCR chỉ là text hypothesis, không map address; chọn package sau POC license/runtime |

## 3. Version/reproducibility gate của M00
1. Chọn exact .NET SDK patch đang được support, ghi global.json; không hardcode patch trong tài liệu thiết kế khi chưa restore/build.
2. Directory.Packages.props quản lý tập trung PackageVersion; project không tự chọn version riêng.
3. Restore lần đầu sinh lock file; CI Windows restore --locked-mode, build, test. Kiểm .NET SDK CLI syntax theo version. Không dùng wildcard, prerelease trừ ADR.
4. Sinh THIRD-PARTY-NOTICES.md (name, version, source, license, copyright, native assets, redistributable conditions), dependency list và SBOM.
5. Scan vulnerability (dotnet package list --vulnerable --include-transitive hoặc cú pháp được SDK xác nhận), audit code signature/source, bỏ gói không cần.
6. Mỗi package POC: một test tối thiểu build/run chứng minh behavior chính. Khóa lại khi thay API. Không chỉ tin README.

## 4. POC theo thư viện
- CsWin32: chỉ query/read target fixture, Win32 error propagation + SafeHandle disposal; x86 fixture và x64 fixture. Không request ALL_ACCESS.
- FlaUI: fixture WPF button/text field, UIA element name/bounds; custom canvas fallback; UIA worker timeout.
- Iced: fixture bytes từ source tự viết, decode đúng ở 32/64 mode; truncated/invalid bytes; module-relative IP đúng.
- TraceEvent: fixture EventSource, live/ETL capture, filter session and PID, track loss/permission; không event traffic ngoài phạm vi.
- SQLite: migrate schema, atomic transaction + rollback, UTF-8 Vietnamese, busy handling, project reopen.
- Ghidra: import binary fixture được quyền trên máy Windows; analyzeHeadless time limit, parse exported JSON, validate fingerprint, no arbitrary scripts.
- DbgHelp: local symbol file fixture, unknown symbol fallback, serialize access [S10]; no outbound server by default.
- Toolkit/AvalonEdit: render 10k candidates via virtualization, rapid switch tabs no leak.

## 5. Nguồn chính thức
[S01] .NET support policy: https://learn.microsoft.com/en-us/dotnet/articles/core/versions/lts-current (NET 10 LTS; lịch hỗ trợ công bố).
[S02] WPF: https://github.com/dotnet/wpf ; MVVM Toolkit license: https://github.com/CommunityToolkit/dotnet/blob/main/License.md
[S03] CsWin32: https://github.com/microsoft/CsWin32 ; https://github.com/microsoft/CsWin32/blob/main/LICENSE
[S04] ReadProcessMemory: https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-readprocessmemory ; VirtualQueryEx: https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-virtualqueryex
[S05] IsWow64Process2: https://learn.microsoft.com/windows/desktop/api/wow64apiset/nf-wow64apiset-iswow64process2
[S06] FlaUI: https://github.com/FlaUI/FlaUI ; https://github.com/FlaUI/FlaUI/blob/main/LICENSE.txt ; Inspect accessibility: https://learn.microsoft.com/en-us/windows/win32/winauto/inspect-objects
[S07] Iced C#: https://github.com/icedland/iced/blob/master/src/csharp/Intel/README.md ; https://github.com/icedland/iced ; AvalonEdit: https://github.com/icsharpcode/AvalonEdit
[S08] TraceEvent: https://github.com/microsoft/perfview/blob/main/documentation/TraceEvent/TraceEventLibrary.md ; MIT metadata: https://github.com/microsoft/perfview/blob/main/src/TraceEvent/Microsoft.Diagnostics.Tracing.TraceEvent.nuspec
[S09] Microsoft.Data.Sqlite: https://github.com/dotnet/efcore
[S10] DbgHelp (single-threaded synchronization): https://learn.microsoft.com/en-us/windows/win32/debug/about-dbghelp
[S11] Ghidra: https://github.com/NationalSecurityAgency/ghidra ; headless README: https://github.com/NationalSecurityAgency/ghidra/blob/master/Ghidra/RuntimeScripts/support/analyzeHeadlessREADME.md ; https://github.com/NationalSecurityAgency/ghidra/blob/master/LICENSE
[S12] Process Monitor: https://learn.microsoft.com/sysinternals/downloads/procmon
[S13] xUnit: https://github.com/xunit/xunit ; https://github.com/xunit/xunit/blob/main/LICENSE
[S14] BenchmarkDotNet: https://github.com/dotnet/BenchmarkDotNet
[S15] Serilog: https://github.com/serilog/serilog

Các link là tài liệu truy cập để AI xác minh API/compatibility, không phải lệnh yêu cầu tải file hoặc đóng gói tất cả thư viện.

## 6. Bổ sung v1.1 — AI Gateway
M16 dùng HttpClient + System.Text.Json + Microsoft.Extensions.Http, official OpenAI .NET SDK (MIT upstream) tùy chọn; adapters riêng REST cho Claude, Gemini, Grok và Meta Muse; Codex SDK/CLI runner tùy chọn, xác thực key đúng protocol. Secret store DPAPI CurrentUser/Credential Manager sau POC. JSON Schema validator sau license/compatibility POC. Xem docs/10_AI_GATEWAY.md phần 2–3 (nguồn chính thức, quyền, API key, quotas). Không giả định API miễn phí hoặc mọi provider OpenAI-compatible. M00 khóa version và kiểm transitive; chưa có key, live API tests NOT RUN.
