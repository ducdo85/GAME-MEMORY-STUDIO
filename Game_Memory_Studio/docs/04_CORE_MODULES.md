# 05 — Module cards M00–M05 (V1)
Mỗi module là một work package độc lập, có owner, port, UI behaviors, constraints, tests. Fixture data không phải dữ liệu thực JX1.

## M00 — Foundation, Contracts, Scheduler, Authorization
**Owner:** AI Lead + architect. **Depends:** không. **Consumers:** tất cả.
**Deliverables:** solution skeleton, contracts freeze, common Result/Error, typed enums, DI, clock, job manager, permission policy, package lock, ADRs; mock implementations, contract-test suite.
### Features
- F001.1 Boot: load versioned config; safe defaults; malformed config moves to recovery preview, not crash; app starts even if monitor unavailable.
- F001.2 Job scheduler: one active scan/session; enqueue, start, progress, cancel, complete, fail; snapshots bounded. Cancellation from UI, close, session exit; release resources in finally. No duplicate completion.
- F001.3 Policy: provider sources fixture/snapshot/static/authorized live; explicit authorization per session + operation. Check at boundary and again before each sensitive operation. Invalid/expired scope → deny; no fallback privilege.
- F001.4 Logging: structured logs with rolling file & size cap, correlation IDs, privacy filter. UI job log concise, detail expandable.
- F001.5 Dependency structure: Contracts DTOs independent; ports/mock exact; build central. Version negotiation: producer/consumer schema major mismatch reject; unknown compatible optional fields preserved/ignored with warning; no silent schema conversion.
### UX/Errors
Global job center shows elapsed, state, cancel; failure offers retry as fresh job. Cancelled jobs not reported as success. Start with project unopened; no background attach or scan.
### Acceptance
T000 contract serialization round-trip; T001 cancellation and duplicate-completion; T002 scope expiration/unauthorized deny; T003 policy test asserts no write capability; T004 dependency graph and build; T005 clock injectability and monotonic ordering; T006 bad config recovery.

## M01 — Process Catalog, Architecture, Session
**Depends:** M00. **Ports:** IProcessCatalog, ISessionManager, IModuleCatalog, IAddressResolver. **Dependency:** CsWin32 + native system APIs.
### F010.1 Process list
Input search by process name/PID, sort columns. Output row PID, image name, start time, architecture if accessible, top-level window(s), accessible/unknown. Do not open handles with excessive rights. Refresh manual or periodic 2s optional. If process exits between enumerate/inspect, row marked exited. Unknown and inaccessible targets stay distinguishable.
### F010.2 Attach
Double click or Attach button opens summary and consent; validates PID + creation identity and scope. Query target architecture using supported Win32 architecture query (see S05). Host x64 handles x86/x64; pointer width belongs target. Target architecture unknown → attach disabled. Use query/read access as required for features, no PROCESS_ALL_ACCESS. SafeHandle release on detach/exit.
Session badge with PID, architecture, process start, provider, access status, SessionId. If OS access denies, show AccessDenied from native code, not ask for bypass. Process exit cancels ongoing operations. Window title may change; not identity. If module fingerprint unavailable, label Unknown; rebase disabled and raw reference remains session-only.
### F010.3 Module catalog & address resolution
List image modules with base/size/arch/path (redacted default)/fingerprint optional. ModuleRva resolution requires matching module identity and bounds. Absolute references require exact session; snapshot refs require exact artifact. Address overflow, module not loaded, wrong version fail explicitly.
### Tests
T010 inspect own x86/x64 fixture; T011 process exit during read; T012 fake reused PID with different start; T013 mismatch architecture, inaccessible scopes; T014 module bounds/overflow/fingerprint mismatch; T015 repeated attach/detach handle leak check.
### Handoff
Session state machine tested, known Win32 errors + permission behavior, README with fixture workflow. No other module opens raw process handle.

## M02 — Window Picker & UI Inspector
**Depends:** M00/M01. **Ports:** IWindowInspector. **Deps:** CsWin32, FlaUI.UIA3. Input physical point.
### F020.1 Crosshair
Button Pick Window enters picker; mouse moves show candidate outline and tooltip title/PID, updates at 10–20 Hz; own app/crosshair overlay not treated as target. Escape cancels; select click fixes candidate; only preview, not attach. Multi-monitor negative coordinates and DPI conversion; physical screen coords retained, WPF device-independent coords converted explicitly. Window can disappear mid-hover; return Unavailable. Picker does not alter target process.
### F020.2 Inspect element
On selected point, query accessibility element in dedicated worker with timeout, return available name/control type/automation ID/class/bounds/accessible properties (do not read password fields). If only top-level window/canvas/no provider, return WindowOnly. If timeouts/inaccessible return partial HWND info with reason. No invented control IDs or address. UIA may give root element only.
### F020.3 Marker
"Create Marker" records timestamp, selection, label, notes, session if selected. "Open Timeline" links M11 via selection id. "Open target" prompts M01 authorization. No automatic scan every mouse move.
### UI
Selection/details panel: HWND, PID, thread ID, title, screen point, client point if valid, DPI, bounds, UIA status, human-readable limitation; copy sanitized selectable metadata.
### Tests
T020 WPF button vs custom canvas; T021 DPI 100/150%, negative coord tests; T022 disappearing window; T023 timeout; T024 Escape and overlay ignored; T025 no password text, no false address field.

## M03 — Read-only Memory backend, Region Map, HEX Viewer
**Depends:** M00/M01. **Port:** IMemoryReader. **Deps:** CsWin32, BCL. Consumers M04–08.
### F030.1 Memory map
Query only approved session; enumerate accessible address ranges via VirtualQueryEx. Filter committed readable pages, skip guard/noaccess/unmapped; show even skipped regions in map with reason if permitted metadata. Separate state/type/protection and readable flag. Base/end/size checked; region map is time-specific, not guaranteed current. Pagination, virtual rows. Handle address-space end and zero-size error without infinite loop.
### F030.2 Read
ReadRequest has session, AddressRef, requested length. Resolver verifies identity, range, bounds. ReadProcessMemory requires read permission [S04]; no assumption that all bytes are accessible. Backend reads bounded eligible ranges, returns per-range validity, distinct status/error and bytes read. If page changes/target exits/scope revoked, mark incomplete/stale; do not fill missing with zero as though valid. Cancellation between bounded calls. Pool resources bounded and never leak reused array to consumers.
For offline provider, exact artifact/range and hash validated first. Use same ReadBlock semantics; external code never knows handle. V1 fixture/backend supports synthetic inaccessible gaps.
### F030.3 HEX viewer
Address / bytes / ASCII and interpretation panel; only valid bytes render hex; holes show ??. Row 16 bytes default, jump/bookmark/search in current buffer, select bytes, copy hex, optional UTF-8/UTF-16LE and custom code page for labels with explicit encoding. Show signed/unsigned, float/double, endianness, pointer width. Invalid/truncated text indicates decode errors, no out-of-range reads. No editing/freeze/assembler.
### F030.4 Region filters
By module, selected ranges, readable/protection, size. Preview planned bytes and limits before scan. Default not full dump. UI explains memory map differs from disk PE file offsets. No raw data logged.
### Tests
T030 exact read own fixture; T031 cross-page known gap; T032 stale session, unreadable/partial; T033 address overflow and zero size; T034 x86 pointer/64-bit host; T035 cancellation and buffer lifetime; T036 offline & live result contract compatibility; T037 HEX invalid rendering.

## M04 — Smart Data Scanner
**Depends:** M00/M03. **Port:** IScanService. **BCL:** Span, BinaryPrimitives, ArrayPool, Channels; benchmarks before SIMD/native.
### Feature contract
Searches authorized, scoped bytes or fixture snapshots for typed observations. It does not modify the target. Result candidates are hypotheses, not semantic fields. ScanRequest mode/conditions/type/limit, session scope. Provider and baseline identity mandatory.
| Feature | UI input | Behavior/output |
|---|---|---|
| F040.1 First Exact | type, value, filters | collect observations matching typed value, status/count/coverage |
| F040.2 First Unknown | type, filters | capture scoped baseline, show unfiltered/eligible count, no semantic inference |
| F040.3 Next Scan | comparator, baseline previous or first, operands | retain candidates whose available readings meet comparison; missing marked unknown, not false/0 |
| F040.4 Range/Comparison | between, gt/lt, unchanged/changed, increased/decreased | allow only compatible numeric/string/bytes types; equality semantics explicit |
| F040.5 Delta | increase/decrease by value, tolerance | numeric only; checked range, float tolerance configurable |
| F040.6 String/Bytes | encoding, exact/prefix bytes, max length | bounded lengths, validation; preserve raw encoding and uncertainty |
| F040.7 Group filter | Address range/module/region/validity | filters observations without silently changing baseline |
| F040.8 Scan history | jobs, conditions, baseline refs | history read-only, Undo selects prior result; not process rollback |
| F040.9 Export/pin | selected rows, note, schema | copy/export with provenance, open Watch/HEX; no implied verified semantics |

### Value types
Byte, Int16/UInt16, Int32/UInt32, Int64/UInt64, Float32/Float64, UTF-8, UTF-16LE, bytes. Int compare exact, overflow errors, signedness explicit; float exact or absolute/relative tolerance user-selected, NaN explicit; string bounded, case matching explicit, bytes wildcard only M08 separate. Unknown numeric baseline scope bounded. Alignment configurable, default natural for typed numeric, 1 for bytes/text; show possible missed unaligned hits. Search across chunk boundary only valid continuous bytes — missing ranges never stitched. Endianness little-endian default x86/x64. 
### Jobs & result management
Validate before Begin; plan includes max bytes/results/time/regions. After plan approval, state Running and progress counters; cancel deterministic terminal state. Result sets immutable, lineage references baseline. Store candidates/page IDs instead of full UI arrays. Large result cap marked Truncated, distinguish total seen vs stored; next scan restricted to stored set and warns incomplete. Initial and successive scans document non-atomic sampling.
Partial/invalid values not compared as numbers; count Unavailable separately. Repeated rescan when baseline from different session/version disallowed. If source changes after capture, observation timestamps distinguish.
### UI behavior
First Scan enabled with valid inputs, Next Scan only with compatible baseline; New Scan starts new lineage; Cancel leaves prior completed results intact; sort/filter by value/address/status; row details show source type, width, bytes validity, capture time. No silent auto-refresh of scan result; use watch. UI exports bounded selections or streaming explicitly requested.
### Tests
T040 typed exact fixture for all integer widths; T041 unknown baseline then compare fixture state transition; T042 partial/invalid don't become zero; T043 float + NaN + tolerance; T044 chunk edge & unaligned semantics; T045 incompatible type/baseline; T046 result cap + coverage warning; T047 cancel preserves last completed run; T048 large fixture perf, memory and deterministic sorted results; T049 string bounds and unicode.

## M05 — Watch, Bookmarks, Live Observations
**Depends:** M00/M01/M03, M12 interface. **Port:** IWatchService.
### F050.1 Add item
From scan/HEX/context add named WatchDefinition. Input address ref, type, display format, refresh interval, note, evidence link. Defaults: refresh 500ms, enabled true, state Observed/Unverified. Reference validation before poll; allow fixture/offline read as static. No toggle writable/freeze/edit value.
### F050.2 Refresh & status
Scheduler batches eligible requests, throttles when scanner busy, max 200 active default. Current/previous/time/age/status, changed highlight only for valid comparable observations. Mark Stale on detach/exit immediately; unknown value shown — (not 0). User pause per watch or all; pause does not delete. Error backoff and resume explicit; no reconnect to new process automatically. Duplicate names allowed but IDs unique; group/watch folder.
### F050.3 Chart and logs
Optional bounded ring history (default 600 observations/item), chart numeric only, unknown shown gap; no interpolating unavailable data as actual. Export selected history with timestamp, source, age, validation state. Persist definitions not raw readings by default. Bookmark stores module-relative ref iff fingerprint valid; otherwise session-only.
### Tests
T050 refresh expected values; T051 target exit immediately stale; T052 paused no read; T053 throttling/cap; T054 display missing vs zero; T055 reopen project no auto attach; T056 changing fingerprint needs revalidation; T057 simultaneous scan and watch no UI hang.
