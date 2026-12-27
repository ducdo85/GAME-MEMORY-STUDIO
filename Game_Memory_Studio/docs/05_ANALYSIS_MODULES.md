# 06 — Module cards M06–M09 (V2)
## M06 — Snapshot & Diff (offline replay)
**Depends:** M00/M03/M12. **Port:** ISnapshotService.
### F060.1 Capture
User selects scoped ranges, explicit quota and privacy preview. Show start/end UTC, target identity, architecture, coverage, region map, module fingerprints, artifact SHA-256. Snapshot captures successive reads, so default Consistency=BestEffort; never claim atomic. Use temp artifact and finalize manifest only when complete; cancelled capture cleaned or explicitly marked partial, user decides keep. Record unavailable ranges, not fake zeros.
### F060.2 Import & read
Load snapshot offline, validate schema/length/hash/paths, max uncompressed bytes; no executing content, decompress limits if chosen later. Version mismatched but compatible → migration preview; otherwise reject. Show offline watermark. IMemoryReader same semantics; source identity and time retained.
### F060.3 Compare
Select A/B snapshots and compatible target/version or deliberately labeled cross-version comparison. Compare common readable overlap based on stable references; absent/unmatched range → Missing, not Changed. Output changed ranges and typed diff (old/new/delta), mapped coverage, unknown count. Do not assume address sameness across restarts. Support search/filter changes and evidence links; exports only user selected.
### Tests
T060 exact seeded snapshot; T061 corrupted file/hash rejected; T062 capture cancel and quota; T063 non-overlap/missing distinction; T064 same fixture state diff; T065 changed version warning and rebase policy; T066 replay deterministic.

## M07 — Structure Explorer & Address Path Validation
**Depends:** M00/M03/M05/M06/M12. **Port:** IStructureService.
### F070.1 Schema definition
User manually defines struct: display name, optional size, architecture, field offsets/types, optional array length/encoding, notes. Editor rows Offset / Field / Type / Width / Value / Before / Status / Evidence. Validate fields within bounds, offsets nonnegative, alignment advisory, nested type bounded depth; explicit overlap only for allowed union layouts. Support scalar, bytes, string, nested struct, fixed-size array, pointer-sized display using **target pointer width**. Do not infer semantics automatically from plausible values.
### F070.2 Typed interpretation
Given approved AddressRef and schema, read bounded data and decode valid fields. Mark fields overlapping holes unavailable. Expand nested arrays lazily with row cap; no unrestricted tree recursion. Compare two snapshots showing field matches/diffs with evidence. Field alias/color/note persist separately from observations.
### F070.3 Address path validation
Validate user-provided chains/references against synthetic/authorized snapshots; respect bound on steps/reads, overflow, cycles, module fingerprint and target architecture. Each step emits status, source and resolved reference, validation failure leaves later steps unknown. Compare multiple fixture runs/restarts and report stable or invalid *within tested versions*, not universal. Start V2 với manual validation, sau đó triển khai F070.5 trên snapshot fixture/offline đã duyệt; không scanning protected applications.
### F070.5 Offline Pointer Candidate Explorer (submodule sau F070.3)
Mục tiêu: hỗ trợ xác định **đường tham chiếu ứng viên** trong một snapshot do người dùng có quyền nghiên cứu, không khẳng định con trỏ tự động ổn định qua lần chạy. Input target reference đã quan sát, một hoặc nhiều snapshot fixture/được quyền, range/module scope, pointer size lấy từ architecture, độ sâu tối đa (đề xuất 3 bước để POC), số ứng viên tối đa (đề xuất 1.000), time/disk budget. Output danh sách candidate path gồm base reference, steps, evidence của từng snapshot, rejected reasons, rank labels Tested/Unverified/Invalid. Không tự attach hoặc tái sử dụng reference qua version.
Thiết kế nội bộ: xây index tham chiếu từ những slot hợp lệ trong phạm vi snapshot, sau đó khám phá graph tham chiếu đến dữ liệu đích theo giới hạn đã cấu hình; bỏ qua vùng thiếu và graph cycle, deduplicate cùng identity/path; result truncation hiển thị rõ, không biểu diễn coverage hoàn toàn khi đã giới hạn. M07 không gọi Win32 trực tiếp; đọc từ IMemoryReader offline, không đọc ngoài scope. So sánh independent snapshots chỉ khi fingerprint/reference resolution hợp lệ; đánh dấu đường chỉ khớp một lần là Unverified. Thao tác Validate Selected sử dụng F070.3, không ghi bộ nhớ hoặc tùy tiện đổi target. UX: chọn snapshot & target → Preview scope/budget → Discover → candidate table → Validate on fixture snapshot B → Pin Path / Evidence. Cancel giữ kết quả job trước. Kiểm T077 synthetic graph có cycle, missing slot, false references, giới hạn/truncation; T078 repeated fixture snapshots với một đường bền và một đường giả; T079 architecture mismatch, cancel và quota.
### F070.4 Save/import structure
Version structure schema, preserve immutable previous version; JSON export/import validation, no executable script. Link schema to binary fingerprint and observation IDs. M13 sees only verified exported semantic field contract, not raw pointer chains.
### Tests
T070 struct fixture with known signed, float, string, padding; T071 invalid/overlapping/out-of-bounds fields; T072 recursive cycle and max depth; T073 pointer width x86 vs x64; T074 path stale/missing/version change and repeated fixture validation; T075 roundtrip schema; T076 snapshot comparison with missing field.

## M08 — Disassembly, HEX ↔ ASM and Pattern Search
**Depends:** M00/M03/M06, M09 optional. **Port:** IDisassembler/IPatternSearch. **Deps:** Iced.
### F080.1 Decoder
Input bounded valid bytes + starting AddressRef/module RVA + architecture (32/64 mode) and decoder format. Output instruction rows address, module+RVA if known, raw hex, length, mnemonic, operands, flow category, validity, source. No native execution. Decode may be wrong when starting in middle of instruction or data; mark "decode from selected start, function boundary unconfirmed." Unknown bytes interrupt decoding; do not decode invalid gap. Show invalid/truncated instructions explicitly; bounded rows.
### F080.2 Navigation
Click address/offset, previous/next page, selected operand/symbol label if known. Branch target display based on decoded metadata; navigation only when target ref in approved mapped space. Show module headers and symbol origin when known. Code reference and bytes copied to export after preview; do not offer patch, assembler or executable injection. Register/stack view v2 limited to **imported** debug evidence or fixture telemetry, not live breakpoints/interrupts.
### F080.3 Byte pattern search
Input bounded hex pattern within fixture, authorized static binary or captured data, optional wildcard syntax in approved format, explicit max matches and range. Pattern parse validates tokens and length; wildcard-only pattern rejected or requires strict cap. Output matching byte ranges with source, coverage and truncation. Distinguish file offset, RVA, live address; no generalized stable signature claims; version-specific. Show exact bytes/masks in evidence on user opt-in. No generating bypass or patch patterns.
### Tests
T080 known toy asm x86/x64; T081 invalid/truncated/hole; T082 branch display bounds; T083 mode mismatch; T084 malformed pattern and wildcard cap; T085 valid boundary match; T086 data decoded as code marked speculative; T087 non-executable source only.

## M09 — Static Analysis, PE and Symbols
**Depends:** M00/M01/M08/M12. **Port:** IStaticAnalyzer. **Deps:** PEReader, DbgHelp optional, external Ghidra optional.
### F090.1 PE metadata
Open user-selected local binary with permission as data, never execute. Parse image architecture, section count/table, image base, file offsets/RVA mapping, hashes; reject malformed/oversized files, missing sections, overflow; map virtual-only region as no file bytes. Exports/imports metadata when parser supports; distinguish disk file hash vs live loaded module fingerprint. 
### F090.2 Symbol resolution
Resolve symbol only when matching PDB/module identity. DbgHelp calls serialized because APIs not thread-safe [S10]. Offline local symbols default; user may select authorized symbol source and preview outbound path. Missing/wrong version shows Unknown; don't guess names. Record symbol source, address/range, version, available coverage. Live address → module/RVA → static match only exact fingerprint.
### F090.3 Static import adapters
Accept JSON output from user's authorized tools or Ghidra headless adapter for own fixture binary. Adapter runs external process with argument list, isolated workdir, timeout/cancel; user chooses installation, allow-listed script version. No arbitrary shell or auto-run imported scripts. Parse function IDs, ranges, symbols, call graph/xrefs/pseudocode when included; mark inferred vs symbol-confirmed. Copy just relevant selected data to export, preserve source and limitations.
### F090.4 Hybrid view
Disassembly selected known RVA → static function candidate + symbol + evidence. If mismatch, display NotMatched and offer new import, don't rebase blindly. Decompiler output is approximate; distinguish disassembly actual instruction bytes and pseudo code reconstruction. No automatic source rebuild of an existing game.
### Tests
T090 valid x86/x64 own PE, invalid/truncated header; T091 section mapping bounds; T092 correct vs mismatched symbol; T093 concurrent symbol calls serialized; T094 importer rejects schema/path/oversize/timeouts; T095 same fingerprint mapping; T096 optional static integration POC Windows and real Ghidra setup separately.
