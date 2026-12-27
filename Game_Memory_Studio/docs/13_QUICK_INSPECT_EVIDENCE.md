# FINAL — Quick Inspect HUD, Evidence Capture và Repeat Verification
## 1. Mục tiêu và phạm vi
Khi app/game tự sở hữu hoặc có quyền nghiên cứu che GMS, user cần thấy ngay thông tin có thể quan sát tại con trỏ và trong bảng chính, lưu nguyên ngữ cảnh, rồi lặp thử để chọn ứng viên đáng tin cậy. Không suy ra địa chỉ/code chỉ từ pixel; không chỉnh bộ nhớ, hook/inject/bypass. User thay đổi giá trị thông qua UI bình thường hoặc API fixture được phép; GMS quan sát chỉ đọc. 
Bổ sung các nhóm tính năng M02 Quick Inspect, M04 Repeat Verification, M11 Evidence Linking, M12 Context Capture, M14 HUD/UI; M16 tùy chọn phân tích capture có consent. Không thêm module, không thêm nhóm, không thêm route. G08 độc quyền XAML/layout, G00 khóa contracts; các nhóm chỉ cung cấp service/data. FINAL_READ_FIRST.md, registry and work-order plan authoritative.
## 2. Hai giao diện đồng bộ — một observation object
### 2.1 HUD modes
- Off mặc định. Kích hoạt explicit với session được duyệt, status badge và Stop. Không quét bộ nhớ theo mọi pixel hover.
- Compact HUD theo cạnh con trỏ (320×160 DIP đề xuất, offset 16): target/source, screen/client point nếu có, UIA name/type/value không nhạy cảm, selected candidate/RVA chỉ nếu đã liên kết bằng evidence, trạng thái và tuổi dữ liệu. Một số ít link.
- Expanded HUD 420×300 DIP (scroll): UIA details, ứng viên đã chọn, stage và source, tối đa 3 instruction hợp lệ khi có concrete code reference từ M08/09 hoặc imported authorized trace/fixture telemetry. Không có thì "Chưa xác định". Không tự đặt hàm/địa chỉ.
- Pinned: cố định vị trí hoặc dock mép màn hình; giữ observation, cho user copy/capture/mark trial. Không bám chuột. Main tool đồng bộ HoverObservation ID + revision; toàn bộ chi tiết, timeline/source links, Follow/Freeze.
- G08 WPF overlay window riêng, user bật. Không kích hoạt focus/cướp thao tác mặc định, click-through; mode tương tác chỉ khi user chủ động bật trong GMS. G01 phụ trách native window/cursor identity, hotkey và DPI qua adapter được duyệt. HWND overlay không được pick; clamp current monitor work area, flip side ở sát biên, physical↔DIP, monitor có tọa độ âm. Fullscreen/protected/unsupported: fallback main/tray hoặc pinned second-monitor, không ép overlay/bypass. Pause nếu target scope hết hạn hoặc đổi process.
- Hotkeys đề xuất có thể đổi: Ctrl+Shift+F8 toggle HUD, F9 (cùng Ctrl+Shift) Freeze/Pin, F10 Capture, F11 mark Before/After trial. Chỉ register khi feature enabled + user xác nhận; nếu conflict báo và cho sửa, unregister khi stop/close. Không cài keyboard hook hoặc ghi phím. Escape trong tool dismiss.
- Throttle pointer updates ~10Hz, debounce 150–250ms, UIA async timeout ~500ms; coalesce/latest request wins, hủy hoặc bỏ late result. Cache briefly cùng UI element kèm tuổi. Không full scan/đọc memory cho từng hover. On element disappearing/denied/timeout: WindowOnly/Unavailable.
### 2.2 Tiers dữ liệu
| Tier | Dữ liệu có được | Nhãn |
|---|---|---|
| A | coords, HWND/PID, process/session identity | Window identified |
| B | UI Automation name/type/value/bounds nếu provider có | UI element observed |
| C | candidate/watch đã chọn, old/current, trials | Candidate linked/correlated |
| D | concrete code reference + module version + valid instruction/static/imported trace | Code reference identified |
| E | independent fixture ground truth hoặc verification | Verified in tested scope |
UIA identifies accessible element, pixel không là address. Custom-rendered canvas có thể chỉ trả window/point. Candidate link và code link tách nhau, cần evidence ref, không suy diễn tự động. 
Microsoft docs: UIA ElementFromPoint https://learn.microsoft.com/en-us/windows/win32/api/uiautomationclient/nf-uiautomationclient-iuiautomation-elementfrompoint ; WPF FromPoint (physical coordinates) https://learn.microsoft.com/en-us/dotnet/api/system.windows.automation.automationelement.frompoint ; WindowFromPoint https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-windowfrompoint ; Windows Graphics Capture https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/screen-capture. Verify API signatures and POC on Windows; fallback gracefully.
## 3. Capture Context — lưu toàn bộ ngữ cảnh hiển thị
Hotkey hoặc nút Capture tạo snapshot bất biến của **view hiện tại**: session, route, filter, sort, page, selection, visible rows, current inspector/HUD observation, source/evidence links, trial results. Ghi view revision và thời điểm start/end; nếu target đổi/mất dữ liệu đánh dấu stale/partial, không âm thầm refresh.
- Chọn scope: Visible view only (default), Selected rows, All filtered retained results (preview count/size/approval + stream/quota). Không đồng nhất visible 8 rows với toàn bộ candidate set; export coverage, total known?, truncation. 
- Định dạng JSON + CSV bảng + Markdown/TXT summary, local project. Mỗi field kèm source, validity, time, identity. Include missing reason thay vì bịa.
- Optional screenshot approved window/region (not entire desktop by default); explicit consent and documented capture picker/OS indicator; unsupported/blocked show reason, no bypass. Screenshot interval may differ slightly from data sampling; no atomic claim. Redact preview; no password values, paths/usernames/keys or sensitive memory by default.
- Raw ASM/bytes selected and scoped only after permission; decode actual valid bytes or imported data with source/limitations. Function link only if actual static/symbol/imported evidence, module fingerprint matches. If unavailable report unavailable. No whole process memory dump. No automatic upload to AI; M16 preview + destination consent.
Bundle:
Capture-<id>/
  manifest.json (schema, session/source/interval, scope/count/coverage, artifact list)
  ui-context.json (coords, screen/client, DPI, UIA, source/status)
  candidates.csv (visible or chosen retained rows + prior/current/verification)
  instructions.json (linked selected code or unavailable reason)
  evidence.json (linked observation IDs, stages, contradictions)
  verification.json (per-trial before/after/expected/outcome/control)
  summary.md (readable)
  screenshot.png (optional consent)
  checksums.json (SHA-256 included files; not itself)
Hashes validate integrity, not semantic accuracy. Project quota, atomic save, path safety, cancel/error and audit M12. Fields: captureId, schemaVersion, routeId, viewRevision, sessionId, target identity/fingerprint when known, sourceKind, selectionRef, screen/client coords, filter/sort/page, retained/visible count, coverage, limits, linked refs; selected AddressRef/typed value/observedAt and source, module+RVA if available, raw code only opt-in, unknown reason. Capture export can be reopened offline; no auto attach.
## 4. Repeat Verification Workspace
### 4.1 Khác Next Scan
Next Scan lọc result lineage; Repeat Verification giữ shortlist bounded + per-trial snapshots immutable, gồm cả mismatch/unavailable để xem lý do. “Match only” lọc view, không phá evidence. No auto full scan on hover.
### 4.2 Luồng 2–3 lần thử + control
1. Pin shortlist (default cap 200, explicit scope/size). Start Verification, choose type, expected exact value/delta/change/unchanged/increased/decreased/range, float tolerance; label action, 2/3 planned trials.
2. Record BEFORE ngay trước mỗi phép thử, snapshot candidate values/read validity/times/same session. Không tự tái sử dụng baseline; explicit previous-after-as-before optional with gap warning.
3. User thực hiện action được phép bằng UI fixture, then Record AFTER when stable (optional settle delay). GMS đọc lại same refs/type; no write/inject or automated target controls. Record interval + coverage. 
4. Per-candidate outcome Matched/Mismatch/Unavailable/Cancelled. Store before, after, delta, expected comparator, status, timestamps & evidence refs. No delta for invalid/missing/NaN; checked arithmetic/tolerance.
5. Control trial: no action, similar duration/conditions, expected unchanged. Detect unrelated/background timers/caches. Additional independent fixture telemetry/ground truth if available.
6. Summary exact action matches/planned and eligible/readable separately; control result separate. “Strong candidate” if 3/3 matched + control passed, not 100% certainty. Even repeated action match can reflect mirror/cache/derived values. Verified only independent evidence under same identity/scope, not claim code link or path stability after restart.
7. End/cancel preserve completed trials; mark pending cancelled. Exit/PID restart/fingerprint change→stale, no continuation old absolute refs. 
### 4.3 Ví dụ synthetic fixture
Trial 1 Health 1000→900 (−100), trial 2 900→1100 (+200), trial 3 1100→1000 (−100); control 1000→1000 with no action.
| Ứng viên | T1 before→after | T2 | T3 | Control | Matched/planned | Kết luận |
|---|---|---|---|---|---|---|
| A | 1000→900 −100 ✓ | 900→1100 +200 ✓ | 1100→1000 −100 ✓ | 1000→1000 ✓ | 3/3 | Strong candidate |
| B (cache) | 1000→900 −100 ✓ | 900→900 0 ✗ | 900→900 0 ✗ | 900→900 ✓ | 1/3 | Mismatch |
| C (timer-like) | 1000→1010 +10 ✗ | 1010→1020 +10 ✗ | 1020→1030 +10 ✗ | 1030→1040 ✗ | 0/3 | Control failed |
| D (unknown) | 1000→? | 900→1100 +200 ✓ | ?→? | unavailable | 1/3, 1/1 readable | Insufficient |
A đúng theo expected in example; cần independent verification để xác nhận semantic field. D không được báo 100% chỉ vì 1/1 readable. 
### 4.4 UI Scanner and HUD
Same route gms.m04.scanner. Toolbar Start verification, Record before, Record after, Control trial, Capture context; enable by state. Verification mode optional, ordinary scan intact. Columns candidate/type/current, T1 before→after Δ, T2, T3, control, matches, coverage, stage; expand cells with expected/source/timestamps. Badge/text Changed vs Expected match vs Unexpected change; unknown explicit. HUD shows experiment state and summary counts, not whole grid. 
State Idle→Ready→BeforeCaptured→AwaitingUserAction→AfterCaptured→TrialComplete→Next/Control/Completed; Cancelled/Stale/Failed. AFTER disabled before BEFORE. Serialize reads/job. Never imply hover knows address. 
## 5. Ownership and contracts (G00 freeze)
| Work | Owner | Boundary |
|---|---|---|
| Cursor/window/UIA/hotkey | G01 M02 | IWindowInspector + proposed approved hotkey port |
| HUD, inspector, all XAML and commands | G08 M14 | bind immutable observations, no raw memory |
| Trial readings/comparators | G02 M04 | proposed IVerificationService uses IMemoryReader |
| Evidence association/verification | G05 M11 | source/status/limitations; independent confirmation |
| Capture bundle & export | G06 M12 | proposed IContextCaptureService; optional screenshot via G01 approved OS adapter |
| AI capture review | G10 M16 | explicit preview/destination consent |
| Contracts and scheduler | G00 M00 | new canonical DTOs & port; no feature edits |
| Fixture tests | G09 M15 | independent oracle |
Exact work-order prerequisites at work-orders/plan.json; G00 assigns tickets, no feature owner modifies UI.

Proposed DTOs:
HoverObservation { observationId, sessionId?, requestSequence, physicalPoint, clientPoint?, monitorId?, dpi?, uiSelectionId?, observedAt, status, linkRefs[], sourceKinds[], missingReasons[] }; links separately evidence-backed.
TrialDefinition { trialId, experimentId, index, kind Action/Control, expectedComparator, typedOperand/tolerance?, plannedCandidateIds[], sessionId, label, requestedAt }; TrialObservation { beforeRef?, afterRef?, status, measuredDelta?, outcome, expected, source, capturedInterval, evidenceRefs }; CandidateTrialSummary { candidateId, actionMatches, actionPlanned, actionEligible, controlOutcome, coverage, stage, limitations }.
CaptureContextRequest { captureId, viewRevision, sessionId?, selectedScope, visibleRowsRef, filters, sort, selectedRef?, includeScreenshot, includeRawSelectedCode, approvedScope, redaction, maxBytes }; ContextCaptureManifest { artifacts[], scope, count, coverage, omittedReasons, captureInterval, hashes, refs }.
Ports IVerificationService (Begin, RecordBefore, RecordAfter, Control, GetSummaryPage, Cancel), IContextCaptureService (Preview, CaptureLocal, Export). Exact C# signatures and error handling fixed by G00 before implementation; no duplicate contracts.
## 6. Tests (planned; not executed)
T021A hover cache and late sequence; T021B no focus steal/own HWND; T021C multi-monitor negative coords/DPI/clamp; T021D custom canvas + fullscreen fallback; T021E key conflict/cleanup. T041A–F trial oracle, drift control, partial not matched, cancel/stale, float tolerance, immutable history. T121A–D capture frozen revision, visible vs retained scope, absent link reason, redaction/screenshot consent/protected unsupported. T141A–B HUD/main obsId equality, focus and sizing. Actual Windows fixture tests required.
## 7. MVP order
1 Hover metadata + compact HUD/pin/main sync; no code inference. 
2 Repeat Verification 3 trials + control from shortlist; saves manual copy/compare. 
3 Local structured capture and screenshot opt-in after separate Windows POC. 
4 Evidence-backed code linkage/static refs, M16 AI review with consent; defer OCR (text hypothesis only, no memory address) and advanced cross-source correlation.
