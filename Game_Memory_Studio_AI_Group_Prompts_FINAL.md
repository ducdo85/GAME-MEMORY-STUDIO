# 11 CÂU LỆNH GIAO VIỆC — COPY RIÊNG TỪNG NHÓM

Gửi cùng **toàn bộ ZIP V1.4 FINAL hoặc repository chứa nó**. G00 trước, G09 fixture sau khi freeze; nhóm khác chỉ nhận work order Ready. Mỗi prompt giữ nguyên mã nhóm, không tự đổi. G00 tạo ticket cụ thể từ plan.json; nếu chưa có ticket thì AI dừng trước khi code. G00 bootstrap được user giao qua prompt G00.

---

# G00 — Chief Architect & Integrator

Bạn được tôi (chủ dự án) giao cố định nhóm G00, module M00. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G00.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/02_ARCHITECTURE.md; docs/03_LIBRARY_CATALOG.md; contracts/01_CONTRACTS.md; contracts/02_AI_CONTRACTS.md; docs/11_MULTI_AGENT_GOVERNANCE.md; docs/13_QUICK_INSPECT_EVIDENCE.md; governance/ui-extensions.json.

Nhiệm vụ chính: Tạo và freeze solution/actual C# DTO, interfaces, DI, scheduler, auth scope, errors/jobs, presentation contracts, package lock, CI guard trusted base. Thống nhất API signatures cho mọi module (bao gồm HUD, Trial, Capture, AI), tạo skeleton assemblies/ports để các nhóm build được. Freeze public API baseline SHA-256; chỉ sau đó issue ticket G09 và nhóm ready; phối hợp G08 xác nhận prototype. Là integrator duy nhất, không viết thay engine.

Bắt đầu nhiệm vụ WO-000, sau đó WO-000-B. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-000 — Create actual solution, empty feature projects, shared contracts/ports and safe mock capabilities, scheduler, policy, dependency locks, CI, path guard and contract/API tests. Prereqs: none. Nghiệm thu: Windows SDK restore/build; exact C# public API registry; no feature business implementation; T000–006; initial freeze candidate.

- WO-000-B — Finalize QuickInspect, Verification and Capture DTO/ports, commands/route/overlay registry, presentation contracts and hash. Freeze combined contract v1.4. Prereqs: WO-000. Nghiệm thu: No phantom types or ambiguous signatures; compile contract tests and approved API hash; assign only ready tickets.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Contracts/, src/Gms.Application/, src/Gms.Bootstrap/, src/Gms.Presentation.Contracts/, tests/Gms.ContractTests/, governance/, scripts/guards/, docs/adr/, .github/, licenses/, handoffs/G00/, agents/, contracts/, docs/design/, work-orders/, prompts/, audit/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G01 — Windows & Read-only Memory

Bạn được tôi (chủ dự án) giao cố định nhóm G01, module M01, M02, M03. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G01.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/04_CORE_MODULES.md M01–M03; docs/13_QUICK_INSPECT_EVIDENCE.md; docs/03_LIBRARY_CATALOG.md.

Nhiệm vụ chính: Implement process/catalog/session identity+module references, approved read-only native backend, region/read partial/errors, window picker/UIA, optional hotkey/hover lifecycle and approved capture capability. No P/Invoke other groups; no write/driver/injection; x86/x64 fixtures. Return typed DTO/ports to G02/G03/G04/G05/G08; no XAML.

Bắt đầu nhiệm vụ WO-010. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-010 — Authorized process/session/module catalog, identity and reference resolver. Prereqs: WO-015-A. Nghiệm thu: T010–015, x86/x64, PID reuse, exit and cleanup.

- WO-020 — Window picker and UIA async inspector. Prereqs: WO-010. Nghiệm thu: T020–025, DPI/window-only, no code inference.

- WO-030 — Read-only memory region map and reader port. Prereqs: WO-010. Nghiệm thu: T030–037, permissions, valid ranges, partial, pointer width.

- WO-020-B — Authorized hover observation, hotkey lifecycle, DPI and scope; optional screenshot provider capability POC. Prereqs: WO-020, WO-015-B. Nghiệm thu: T021A–E; late results ignored; no pixel→address; unsupported fallback.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Infrastructure.Windows/, src/Gms.Features.Target/, src/Gms.Features.Picker/, src/Gms.Features.Memory/, tests/Gms.UnitTests.M01/, tests/Gms.UnitTests.M02/, tests/Gms.UnitTests.M03/, handoffs/G01/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G02 — Scanner & Watch

Bạn được tôi (chủ dự án) giao cố định nhóm G02, module M04, M05. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G02.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/04_CORE_MODULES.md M04–M05; docs/13_QUICK_INSPECT_EVIDENCE.md; UI binding matrix.

Nhiệm vụ chính: Implement typed comparison and bounded scan job/filter/lineage, fake backend first, then fixture live integration; Watch stale and read scheduler; Repeat Verification with immutable before/after 2/3 action trials + no-action control, expected value/delta, planned/readable separate. Use IMemoryReader, do not duplicate native APIs or type definitions, never write/freeze. Return ScanResult/WatchReading/CandidateTrialSummary to G08.

Bắt đầu nhiệm vụ WO-040-A. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-040-A — Typed scan job/filter/lineage with fake provider; no native APIs. Prereqs: WO-015-A. Nghiệm thu: T040–049 applicable mock tests; deterministic paging, caps, cancellation.

- WO-040-B — Wire scanner to approved reader on own fixture. Prereqs: WO-040-A, WO-030. Nghiệm thu: All M04 fixture integration, no duplicate reader.

- WO-050 — Watch list scheduler, freshness, bookmark definitions and persist approved references. Prereqs: WO-030, WO-120-A. Nghiệm thu: T050–057, missing/stale/cancel, no write/freeze.

- WO-040-C — Repeat Verification shortlist, immutable 2/3 action trials and no-action control; per-candidate coverage/match and timestamps. Prereqs: WO-040-B, WO-050, WO-015-B. Nghiệm thu: T041A–F; deterministic fixture, no write; 3/3 not claimed semantics.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Features.Scanner/, src/Gms.Features.Watch/, tests/Gms.UnitTests.M04/, tests/Gms.UnitTests.M05/, handoffs/G02/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G03 — Offline Data & Structure

Bạn được tôi (chủ dự án) giao cố định nhóm G03, module M06, M07. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G03.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/05_ANALYSIS_MODULES.md M06–M07; contracts and evidence schema.

Nhiệm vụ chính: Implement scoped snapshots/capture/import/diff with manifest hashes and valid-ranges; shared IMemoryReader offline, structure fields, bounded offline pointer candidate exploration/path validation on authorized snapshots; version/identity, cycles, bounds and unknown explicit. No unrestricted live pointer scan, no duplicate reader.

Bắt đầu nhiệm vụ WO-060. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-060 — Snapshot format/capture/import/diff; offline reader semantics. Prereqs: WO-030, WO-120-A, WO-015-B. Nghiệm thu: T060–066; integrity, coverage, gaps and cancellation.

- WO-070 — Typed structure and bounded offline reference/path validation/explorer against approved snapshots. Prereqs: WO-060. Nghiệm thu: T070–079; bounds/cycles/mismatch/rebase.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Features.Snapshot/, src/Gms.Features.Structure/, tests/Gms.UnitTests.M06/, tests/Gms.UnitTests.M07/, handoffs/G03/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G04 — Binary & Static Analysis

Bạn được tôi (chủ dự án) giao cố định nhóm G04, module M08, M09. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G04.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/05_ANALYSIS_MODULES.md M08–M09; docs/03_LIBRARY_CATALOG.md; docs/13_QUICK_INSPECT_EVIDENCE.md.

Nhiệm vụ chính: Implement Iced decoder, bounded selected-byte pattern inspection, invalid instruction/gap statuses, PE/RVA and symbols/static import; optional Ghidra outside process with safety limits, exact fingerprints, no invented functions or code from pixels. Read-only, no patch/assembler/injection. Return instruction/static evidence references.

Bắt đầu nhiệm vụ WO-080. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-080 — Iced decoder and authorized selected-byte/pattern inspection. Prereqs: WO-030, WO-060. Nghiệm thu: T080–087; invalid gaps and architecture/ranges, no patch.

- WO-090 — Authorized PE/symbol/static import; optional Ghidra capability. Prereqs: WO-080, WO-120-A. Nghiệm thu: T090–096; mismatch and unavailable explicitly; Ghidra optional not simulated.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Features.Disassembly/, src/Gms.Features.StaticAnalysis/, tests/Gms.UnitTests.M08/, tests/Gms.UnitTests.M09/, handoffs/G04/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G05 — Observability & Correlation

Bạn được tôi (chủ dự án) giao cố định nhóm G05, module M10, M11. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G05.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/06_MONITOR_CORRELATION.md M10–M11; docs/13_QUICK_INSPECT_EVIDENCE.md; evidence schema.

Nhiệm vụ chính: Implement ETW provider capability and bounded timeline, PID/session/time and lost events; marker/correlation/evidence claims with independent validation. Link HUD candidate, trial and selected code refs only if supported by concrete evidence; distinguish source and hypothesis. No driver or fabricated causality.

Bắt đầu nhiệm vụ WO-100. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-100 — ETW capability and bounded fixture timeline. Prereqs: WO-010, WO-120-A, WO-015-B. Nghiệm thu: T100–106; scope/loss/provider capability.

- WO-110 — Marker/time/evidence correlation, controlled fixture validation stage. Prereqs: WO-020, WO-050, WO-060, WO-080, WO-100, WO-120-B. Nghiệm thu: T110–116; no causal claim, independent evidence only.

- WO-110-B — Link HUD/candidate/code evidence and trial records, distinguish explicit source vs hypothesis. Prereqs: WO-110, WO-020-B, WO-040-C, WO-090, WO-120-D. Nghiệm thu: T141A/source linkage; static mismatch, absent code explicit.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Features.Events/, src/Gms.Features.Correlation/, tests/Gms.UnitTests.M10/, tests/Gms.UnitTests.M11/, handoffs/G05/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G06 — Storage & Export

Bạn được tôi (chủ dự án) giao cố định nhóm G06, module M12. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G06.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/06_MONITOR_CORRELATION.md M12; docs/13_QUICK_INSPECT_EVIDENCE.md; both schemas.

Nhiệm vụ chính: Implement SQLite project metadata, migration, artifacts, structured export/redaction; preserve source/time/coverage, bounded capture from frozen view revision, scope visible/selected/retained; checksums, verification history; optional screenshot through approved adapter. AI report repository no credentials; no raw dump/default screenshot. Single DB migration owner.

Bắt đầu nhiệm vụ WO-120-A. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-120-A — V1 project storage, JSON/CSV export, redaction, reopen offline. Prereqs: WO-000-B. Nghiệm thu: V1 M12 tests T120–128 applicable; schema/atomic persistence.

- WO-120-D — Capture frozen visible/context bundle, view revision, selected/retained scope, checksums/redaction. Optional approved screenshot only if provider POC. Prereqs: WO-120-A, WO-020-B, WO-040-C. Nghiệm thu: T121A–D; no raw dump/default screenshot, unavailable code explicit.

- WO-120-B — Storage migrations/events/snapshot/structure/evidence/export. Prereqs: WO-120-A, WO-060, WO-100, WO-070. Nghiệm thu: T120–128 applicable V2, schema/retention/integrity.

- WO-120-C — AI report persistence and export references via shared port. Prereqs: WO-120-B, WO-160-A. Nghiệm thu: Schema/redaction/usage nulls; no provider SDK or secret in database.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Infrastructure.Storage/, src/Gms.Features.Export/, tests/Gms.UnitTests.M12/, handoffs/G06/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G07 — Automation QA

Bạn được tôi (chủ dự án) giao cố định nhóm G07, module M13. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G07.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/07_AUTOMATION_UI.md M13; docs/08_TESTS_RELEASE.md; fixture contract.

Nhiệm vụ chính: Implement standalone authorized fixture/API QA semantic-state adapter, rule/dry-run/replay and approved test intent, stale/unknown suppression, cancellation/rate/deadline. No raw memory access, no Win32 input emulation or game bot for third-party services. Return TestRun and logs.

Bắt đầu nhiệm vụ WO-130. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-130 — Fixture-only approved QA bridge, replay/dry-run. Prereqs: WO-015-C, WO-015-F, WO-015-A, WO-120-B. Nghiệm thu: T130–137; stale/stop/rate/consent, no raw memory input or third-party control.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Features.TestBridge/, tests/Gms.UnitTests.M13/, handoffs/G07/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G08 — UI Shell & UX

Bạn được tôi (chủ dự án) giao cố định nhóm G08, module M14. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G08.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/07_AUTOMATION_UI.md M14; docs/12_UI_FREEZE.md; docs/13_QUICK_INSPECT_EVIDENCE.md; ui-starter/design; governance/ui-routes.json + ui-extensions.json.

Nhiệm vụ chính: Sole visual owner: migrate WPF starter with approved theme + 22 routes + 17 overlay/panel control IDs; all XAML, shared resources, UI presenters/adapters and layout fixed. Validate actual Windows build and DPI, bind typed services; HUD no focus steal, same observation ID, trial controls/capture UI. Feature flags show unsupported/unavailable. Do not implement domain engine, bypass contracts, data access from VM or change IDs unilaterally.

Bắt đầu nhiệm vụ WO-140-A. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-140-A — Validate prototype on Windows (may mock-design earlier after freeze), implement G08 shell and V1 page adapters, gate unavailable future routes. Prereqs: WO-020, WO-040-B, WO-050, WO-120-A. Nghiệm thu: T140–147 applicable; actual build/render, DPI 100/150, route DI, no domain access from VM.

- WO-140-E — G08 HUD compact/expanded/pin, synced inspector, trial panel and capture preview. Use quick manifest; full code links gated pending V2. Prereqs: WO-020-B, WO-040-C, WO-120-D, WO-140-A. Nghiệm thu: T141A–B and UI tests; focus, DPI, observation match, no actual target manipulation.

- WO-140-B — G08 bind V2 pages and approved code linkage into Quick inspector, no extra view ownership. Prereqs: WO-070, WO-090, WO-110-B, WO-140-E. Nghiệm thu: Route registry/DI and all V2 visual states, offline, DPI.

- WO-140-C — G08 QA screen adapter and scope/stop UI. Prereqs: WO-130. Nghiệm thu: Dry-run and disabled state from actual port.

- WO-140-D — G08 AI Provider/Workspace/Review/Debug pages and capability-disabled states. Prereqs: WO-160-E, WO-160-D, WO-120-C, WO-140-C. Nghiệm thu: No actual key display, no core dependency on AI, disabled runner if optional gate not passed.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.App/, src/Gms.Presentation.Shared/, tests/Gms.UnitTests.M14/, handoffs/G08/, src/Gms.Presentation.Pages/, ui-starter/src/, ui-starter/design/, ui-starter/preview/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G09 — Independent QA

Bạn được tôi (chủ dự án) giao cố định nhóm G09, module M15. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G09.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/08_TESTS_RELEASE.md M15; docs/13_QUICK_INSPECT_EVIDENCE.md; work-orders/plan.json and audit.

Nhiệm vụ chính: Independent QA: build own fixture x86/x64 with accessible and canvas UI, deterministic fake backend/oracle, unavailable ranges/event loss/target exit scenarios; subsequent E2E, repeat verification with 3 trials and no-action control, HUD DPI/pinning, capture integrity, API mock/privacy, scope/DI/route and perf. Do not repair other feature code; file defects.

Bắt đầu nhiệm vụ WO-015-A. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-015-A — Independent test target x86/x64, own UIA and custom canvas, deterministic fake reader/event source, ground truth and test matrix. Prereqs: WO-000-B. Nghiệm thu: Fixture build/run on Windows; fake unavailable/partial/late/cancel; no actual third-party binary.

- WO-015-B — Independent V1 E2E, perf baseline, permissions, cancel, exported evidence. Prereqs: WO-140-A. Nghiệm thu: G1 gate evidence: all V1 mandatory tests pass or block; x86/x64 fixture and scope.

- WO-015-C — Independent V2 acceptance with snapshots/structures/ASM/events/correlation. Prereqs: WO-140-B. Nghiệm thu: G2 tests, fixture/custom canvas, source and mismatch tests.

- WO-015-F — Independent Quick HUD, trial and capture suite incl full evidence link upgrade. Prereqs: WO-140-E, WO-110-B, WO-140-B. Nghiệm thu: All T021A–E,T041A–F,T121A–D,T141A–B; quick core may be demonstrated earlier, final gate here.

- WO-015-D — Independent QA bridge integration. Prereqs: WO-140-C. Nghiệm thu: G3 acceptance, report failure/blocked.

- WO-015-E — Independent AI/governance and final integrated gate. Prereqs: WO-140-D, WO-015-D. Nghiệm thu: G4/GFinal: mock/consent/scope/schema+offline regression; live tests explicitly not run if unavailable.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: fixtures/, tests/Gms.WindowsIntegrationTests/, tests/Gms.EndToEndTests/, tests/Gms.Benchmarks/, tests/Gms.GovernanceTests/, handoffs/G09/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).

---

# G10 — AI Gateway & Debug Copilot

Bạn được tôi (chủ dự án) giao cố định nhóm G10, module M16. Dự án: Game Memory Studio V1.4 FINAL. Không được tự chọn nhóm khác hoặc làm module của AI khác.

Đọc toàn bộ dự án để hiểu hệ thống, bắt buộc đọc FINAL_READ_FIRST.md, AGENTS.md, agents/G10.md, governance/group-registry.json, work-orders/plan.json, docs/11_MULTI_AGENT_GOVERNANCE.md, contracts chung, docs/08_TESTS_RELEASE.md và các tài liệu nhóm: docs/10_AI_GATEWAY.md M16; contracts/02_AI_CONTRACTS.md; docs/13_QUICK_INSPECT_EVIDENCE.md; ai-report schema.

Nhiệm vụ chính: Implement provider-neutral gateway, secret profiles and adapters GPT/OpenAI, Claude/Anthropic, Gemini/Google, Grok/xAI, Muse/Meta; optional Codex isolated agent review runner. Consent, context bounds, tool broker, normalized report, budget, cancellation, mock tests and offline fallback. Capture analysis only explicit scope; code review only assigned workspace, no auto merge. No UI, no raw process handles. No real API calls until keys/cost approved.

Bắt đầu nhiệm vụ WO-160-A. Chỉ code work order đã có active ticket, base commit và contract hash thật từ G00; prerequisites Accepted. Nếu chưa ready, đưa plan/test design và báo BLOCKED cho G00. Ngoại lệ duy nhất: G00 prompt này là user cấp bootstrap WO-000/WO-000-B, tạo ticket/commit/hash thực trong quá trình P0, không dùng giá trị giả.

Danh sách nhiệm vụ được cấp quyền yêu cầu (không tự mở cùng lúc):

- WO-160-A — Provider-neutral gateway/adapter mocks, capability profile/secret storage port & error semantics. No UI. Prereqs: WO-000-B. Nghiệm thu: T160–175 applicable mock tests; secret isolation and offline fallback; contract RFC only if needed.

- WO-160-B — REST adapters GPT/Claude/Gemini/Grok/Muse, model capability negotiation, consent/budgets. Live test only keys+cost approval. Prereqs: WO-160-A. Nghiệm thu: Mock transport and error matrix for each; live provider status NotConfigured/NOT RUN without key.

- WO-160-C — Context builder, tool broker, compare/debug/reverse assistant report. Prereqs: WO-160-B, WO-120-C, WO-015-C. Nghiệm thu: Consent, scope, provider normalization, prompt injection handling and evidence refs.

- WO-160-D — Optional isolated Codex runner with explicit worktree/ticket, proposed diff and allow-listed tests only. Prereqs: WO-160-C. Nghiệm thu: Must enforce isolation; otherwise disable runner and offer text-only review, no auto merge.

- WO-160-E — Approved selected capture review via gateway. Prereqs: WO-160-C, WO-120-D, WO-015-F. Nghiệm thu: No outbound default; same snapshot provenance and capture hash, preview consent.

Đọc toàn repo, ghi chỉ file thuộc nhóm và phạm vi ticket. Owned roots: src/Gms.Features.Ai/, src/Gms.Infrastructure.Ai/, tests/Gms.UnitTests.M16/, handoffs/G10/. Không sửa source nhóm khác, shared Contracts/registry/DI/package lock/migrations ngoài quyền. Nếu thiếu API, gửi RFC; không tự định nghĩa trùng. Chỉ G08 sửa giao diện, G00 sửa contracts/registry, G06 migrations. Không tạo repo mới nếu đã có repo được chỉ định.

Làm việc trong branch/worktree riêng. Trước code xác nhận work order, dependencies, input/output, planned paths, test matrix và package/version nếu cần. Sau đó thực hiện code thật, unit test có fixture, xử lý lỗi/partial/cancel, tài liệu tích hợp. Chạy build/test nếu có đúng Windows SDK/runtime; không giả PASS. Chỉ phân tích read-only fixture/target được cấp quyền; không can thiệp hay bypass; không tự gửi memory/API key ra ngoài.

Bàn giao: commit/diff, contract version/hash, changed file list (bao gồm dirty/staged/untracked/rename), guard result, test ID PASS/FAIL/NOT RUN/BLOCKED + output/OS, package/license, known issues và next dependencies. Báo lỗi liên nhóm bằng issue/RFC, không sửa thay. G00 tích hợp theo DAG. Không merge main (G00 chỉ merge sau independent QA và user approvals).
