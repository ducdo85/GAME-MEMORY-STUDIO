# 09 — M15 Test infrastructure, release gates
## FINAL mandatory governance checks
G09 independent tests on registry path ownership, unique module/route IDs, assigned ticket matching work order, duplicate ownership, no group self-claim, contract/API baseline and DI unique keys. Governance guard starter scripts/check_scope.py checks paths supplied by trusted CI; must add git changed/staged/dirty/untracked and symlink checks. G09 owns fixture/integration suites, group owners own unit tests. T160–T175 AI integration tests in docs/10. No live provider tests without supplied key and approved cost. AI disabled must leave V1/V2 unaffected.
## 1. Test target (tự viết, không sao chép game)
Gms.TestTarget là chương trình demo Windows của dự án, build x86 và x64, có UI WPF hoặc WinForms + custom canvas, không kết nối server ngoài. Có controls: Demo Health (1000), Energy (500), Level (42), Zone (3), Position X/Y, status, text Unicode; các giá trị chỉ là fixture. Nút Reset/Advance scenario/Change one field/Change two fields/Keep values/Test events. Fixture state có process-lifetime identity, known ground-truth export qua local API test-only hoặc manifest private test. Fixture build có config debug/release, deterministic seed, sample module symbols, known data buffer, gap simulation through FakeBackend. Không dùng JX1, real network, credentials, guest accounts hay third-party binary.
Ground truth **không được dùng trong scanner production**; chỉ QA oracle. Test target tự cập nhật state trên nút test API để kiểm scanner/watch, không write remote memory.
## 2. Providers for tests
- FakeMemoryProvider: deterministic region map; returns complete, partial, unreadable, target-exit, stale, race conditions, latency; synthetic 32/64 architecture. Can simulate huge sparse ranges without allocating all bytes.
- FakeClock: fixed/time advances; timestamps monotonic; test freshness and timeout.
- FakeEventProvider: fixture sequence and dropped events, out-of-order, mismatched session, noise.
- FakeStorage: in-memory interface tests; SQLite integration separately.
- FakeStaticAnalysis: known function/symbol references and missing/mismatched cases.
- Authorized live integration: only explicitly launched own fixture, using confirmed authorization scope. CI never enumerate/attach unrelated apps.
## 3. Test taxonomy
| Level | What | Environment |
|---|---|---|
| Contract | DTO/error/schema invariants, version negotiation, wire roundtrip | net10.0 |
| Unit | comparator, paths, decoding, result state, filtering, state machine | local or CI, fake provider |
| Integration | Windows query/read, UIA x86/x64, SQLite, ETW fixture, symbols | Windows 11 x64, test fixture |
| E2E | Project → target → scan → watch → export; snapshot and replay | Windows desktop session |
| Regression | Bugs reproduced by fixture seeds, no external process dependency | CI |
| Performance | scoped scan, watch, ETW throughput, UI render/paging; release build | recorded hardware |
| Security/Privacy | policy denial, read-only audit, import path, schema bounds, redaction | Windows + synthetic fixtures |
## 4. Required acceptance suite
T000–T006 foundation; T010–T015 target; T020–T025 picker; T030–T037 memory; T040–T049 scan; T050–T057 watch; T060–T066 snapshot; T070–T079 structure; T080–T087 ASM; T090–T096 static; T100–T106 events; T110–T116 correlation; T120–T128 storage; T130–T137 QA bridge; T140–T147 UX. IDs defined by module card. Track each row PASS / FAIL / NOT RUN / BLOCKED, environment, commit SHA, log artifact. Not-run never marked pass.
### Golden E2E V1
1. Open local demo target x86. Create project, pick window, verify identity and architecture; user confirms scope.
2. Scan fixture scope for known numeric value. Change fixture via UI; rescan, find candidate. Compare with QA ground truth (outside scanner).
3. Add to Watch, verify values/current timestamps; pause; fixture changes; check stale semantics. Inspect read-only HEX.
4. Export selected evidence with valid schema, redaction. Reopen project offline; ensure no auto attach.
5. Exit target during scan/watch; tasks cancel and UI stale. Start new fixture; ensure old session absolute refs invalid.
6. Repeat for x64; test access denied, unreadable gap, unknown initial value, huge result cap, cancel, no leak.
### Golden E2E V2
Capture snapshot A, controlled change, snapshot B, diff. Interpret struct schema from fixture, validate manually supplied path against snapshots. Decode toy code bytes, map module RVA to own binary, import static reference, test mismatch. ETW fixture telemetry timeline; select marker and relate state change; unrelated timer remains noise; custom canvas returns WindowOnly. Export evidence with stage and coverage.
### Golden E2E V3
Import validated bundle, map semantic fields for fixture replay; dry run produces intents only; execute approved fixture test action via documented API, compare actual expected outcome; stale state, invalid command, cancellation suppress actions. No raw-memory access by bridge.
## 5. Metrics (proposed SLO, not benchmark results)
Hardware target: user working-class Windows x64, e.g. 11th-gen i7 / RAM 32GB, SSD. Record precise CPU/RAM/OS, dataset, build Release, iterations, cold/warm, p50/p95 and errors. Numbers are acceptance targets to calibrate POC, not guarantees.
| Metric | Initial target | Measurement |
|---|---|---|
| UI response for ordinary navigation/filter | p95 < 150ms | 100k fake candidate pages |
| Picker preview | update 10–20Hz, p95 < 150ms | normal WPF fixture; UIA async timeout separate |
| Scanner | 100 MiB synthetic scoped scan within 3s target; measure live separately | exact Int32, report throughput, alignment, candidates |
| Memory budget | scan peak additional managed memory < 256 MiB for 100 MiB fixture excluding artifact storage | large/bounded result |
| Cancel | visible Cancelling immediately, terminal within 1s after current bounded request returns | fake latency + live integration |
| Watch | 200 rows refresh 500ms nominal under idle, p95 age < 1.5s | active fixture, record missed polls |
| Timeline | sustain 1,000 fixture events/s for 60s; no uncontrolled memory growth | track lost event count and latency |
| Repeat attach/detach | 100 cycles, no monotonic handle/task/thread leak | own target |
| Accuracy on fixture | deterministic expected matches, no invalid interpreted as zero | all value types, gaps, scope |
| Export | schema valid + provenance, no secrets/default raw bytes | golden schema validation |
If benchmark misses target, document baseline, optimize with profiling, update ADR or scope; do not erase failure. Never compare with tool brand performance using unrelated datasets.
## 6. Release gates
G0: repo/contracts freeze, fixtures + mock, package licenses verified, POC .NET/Win32 x64+x86. 
G1: all V1 must IDs pass on Windows, build and export sample, denied/unreadable/cancel tests, 100 cycle check, baseline perf; no unresolved severity critical/high.
G2: snapshots/ASM/events/correlation integration, provider capability report; verified vs correlated proof; optional static import not release blocker if clearly disabled.
G3: test bridge scoped approval, replay, dry run, rate limit, stop, redaction, schema compatibility.
G4: AI gateway mock normalization, outbound consent, tool scope, schema, budget and agent path gates; live POC per configured provider only with key and consent, disabled pending untested. 
Release package as self-contained or framework dependent x64 after testing both if choosing distribution; no unsigned arbitrary driver or bundled SDK DLL. Include version/build commit, README, limitations, THIRD-PARTY-NOTICES, SBOM, checksums, migration notes, test reports. No claim GMS equals existing tool feature parity.
## 7. CI and documentation artifacts
CI phases restore locked → build release → unit/contract → Windows fixture integration → smoke E2E → dependency/advisory scan → package+notices+checksum. UI interactive tests may need desktop runner; headless CI reports blocked not silently skips. Export test report (TRX or runner-supported format) plus benchmark artifacts. Keep fixture ground truth restricted to test project. Security gate static search for unauthorized write/inject/unsafe APIs in production; review call graph manually; test policy denial.
