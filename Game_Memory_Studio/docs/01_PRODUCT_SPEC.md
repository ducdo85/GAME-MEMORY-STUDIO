# 01 — PRODUCT SPEC (PRD/SRS)
## 1. Bối cảnh
Người dùng thường cần chuyển giữa công cụ tìm bộ nhớ, monitor, disassembler và công cụ phân tích tĩnh. GMS thống nhất việc chọn một target, tìm dữ liệu, xác nhận qua nhiều lần thử, đặt tên ngữ nghĩa, lưu bằng chứng và xuất dữ liệu cho dự án khác. GMS nhắm tới Windows 11 x64, ưu tiên target cũ 32-bit và app/game mẫu do người dùng sở hữu. Không tạo bản sao Cheat Engine/Process Monitor, không truy cập JX1 thực khi chưa được cấp quyền.

### 1.1 Nhóm use case
UC01 Xác định target: chọn tiến trình theo danh sách hoặc kéo tâm ngắm lên cửa sổ; hiển thị lý lịch, kiến trúc, quyền đọc và fingerprint.
UC02 Khám phá dữ liệu: người dùng biết giá trị, khoảng giá trị, kiểu dữ liệu hoặc chưa biết giá trị; chụp quan sát, lọc kết quả qua biến đổi đã kiểm soát.
UC03 Xác nhận: pin ứng viên, theo dõi diễn biến, so sánh phiên quan sát, ghi chú, phân biệt ứng viên đã kiểm chứng với chưa kiểm chứng.
UC04 Khám phá cấu trúc: mở vùng dữ liệu trong snapshot hoặc target được quyền, đọc nhiều kiểu diễn giải, đặt field name và kiểm tra độ nhất quán.
UC05 Phân tích mã máy: xem HEX/ASM tại địa chỉ hoặc RVA đã biết; hiển thị module, bytes, symbol và nguồn; import kết quả static từ binary cấp quyền.
UC06 Quan sát hoạt động: sự kiện file/registry/process/thread/module/network metadata nếu provider có; lọc PID, thời gian; hiển thị mất event.
UC07 Inspect by mouse: xác định HWND, UIA element, tọa độ màn hình/client, capture thủ công; tạo marker rồi xem dữ liệu và event có liên quan.
UC08 Dự án: lưu memory bookmarks, scan history, watch, structures, timeline, notes, phiên bản binary. Mở project offline không tự attach.
UC09 Tích hợp AI: xuất evidence bundle theo schema cố định, minh bạch giả định; AI đọc để phân tích, không tự thực hiện thao tác nguy hiểm.
UC10 Automation QA: nhận state quan sát chuẩn hóa, replay fixture, dựng workflow test/rule engine chỉ qua API được phép.

UC11 AI workspace: API key/profile GPT/OpenAI, Claude, Gemini, Grok, Meta Muse, Codex agent optional. Chọn evidence/ASM/snapshot/stack trace được quyền, xem outbound context và cost/budget, phân tích/compare/đề xuất debug, xuất report versioned. GMS vẫn dùng offline đầy đủ. AI đề xuất, không tự xác minh hoặc tự sửa target.
## 2. Mục tiêu/ngoài mục tiêu
### Must (V1)
- Danh sách target, quyền xác nhận, window picker, x86/x64 metadata.
- Memory map + read-only byte viewer + typed interpretation.
- Exact/unknown initial scan, successive scan, cancel, filters, limit, provenance.
- Watch list live read, note, lịch sử, project local, export JSON/CSV.
- Demo target được tự xây dựng và ground truth; test Windows x64.
### Should (V2)
- Snapshot comparison/offline mode, structure schema, address path validation và offline pointer candidate explorer trong snapshot được cấp quyền, byte-pattern search trong dữ liệu được cấp quyền.
- ASM read-only với Iced, symbol/module mapping, import static offline.
- ETW timeline, filters, trace/replay, mouse marker và evidence correlation.
### Could (V3)
- Ghidra external analysis, confidence calibration, richer evidence, test bridge, reports. M16 AI Gateway/mock and optional live provider integrations V3; Codex agent later after sandbox POC.
### Out of scope (mọi release hiện tại)
- Memory write/freeze/edit, assembler patch, code injection, remote thread, stealth, privilege abuse, driver/kernel monitor, bypass restriction, network packet injection/interception payload, tự động click/spam game hoặc farm bên thứ ba, nhắm địa chỉ của game không có quyền.
- Decompiler nội bộ tự chế, build lại mã nguồn game cụ thể, hiển thị mã máy chính xác chỉ từ tọa độ pixel, cam kết tương đương Process Monitor.

## 3. User journey chi tiết
### 3.1 Chọn target
Home → New Project → Pick Target (PID list hoặc crosshair) → preview process, window, architecture → xác nhận phạm vi. Người dùng tự bấm Attach. Cho phép quyền đọc tối thiểu; nếu OS từ chối thì hiển thị AccessDenied và giải thích, không tự nâng quyền. Trạng thái Attached/Exited/Detached/Unavailable hiển thị ở status bar. Nếu PID được dùng lại, ngắt session cũ; không tự mở tiến trình mới. Mở project không attach lại tự động.
### 3.2 Tìm dữ liệu
Scan workspace: chọn data type, điều kiện, phạm vi module/region, alignment, giới hạn kết quả và thời gian. First Scan hiển thị đang chạy, bytes/regions attempted/read/error, elapsed, progress hoặc indeterminate đúng trạng thái. Kết quả lớn hiển thị phân trang + count actual/at least; không thực hiện hàng triệu UI rows. Thay đổi trạng thái trong fixture; Next Scan so với previous hoặc first baseline đã chọn. Cột Current, Previous, First, Delta, Status, Source, Address. Pin candidate, mở Watch, mở HEX view. Undo scan chỉ quay về tập kết quả lịch sử; không quay lui trạng thái target.
### 3.3 Từ tọa độ chuột đến dữ liệu/mã
Pick → overlay viền HWND / UIA nếu có → freeze selection → show properties. Nếu custom-rendered canvas chỉ biết cửa sổ và điểm, trả WindowOnly. Người dùng đặt marker A, tiến hành thao tác kiểm thử hợp lệ ở fixture, đặt marker B; hệ thống lấy sự kiện và snapshot theo một khoảng thời gian có ghi nguồn. Mở candidate list với evidence, không gắn kết một pixel với một opcode như sự thật. So sánh đối chứng nhiều lần hoặc dùng telemetry fixture để xác nhận.
### 3.4 Lưu và phân tích tiếp
Project Manager lưu config, bookmark, snapshot metadata, watch definitions, evidence. Restart tool → Offline preview; khi người dùng chọn attach lại → kiểm fingerprint. Match thì resolve address reference có thể rebase; mismatch giữ lịch sử và gắn NeedsRevalidation. Không âm thầm chuyển offsets sang binary mới.
### 3.5 Dùng cho QA/automation
Tới tab Export → chọn schema field đã verified/observed, provenance, thời gian, consent. Xuất JSONL hoặc snapshot replay. Test bridge chạy workflow trên simulator/fixture với command API công khai, dry-run mặc định, có giới hạn tốc độ, stop và log. Không kết nối điều khiển dịch vụ game trái phép.

## 4. Ma trận feature → module
| ID | Feature | Module | Release |
|---|---|---|---|
| F001 | Project/DI/core config | M00/M12 | V1 |
| F010 | Process list, architecture, session | M01 | V1 |
| F020 | Pick Window/UIA inspect | M02 | V1 |
| F030 | Memory map, read & hex | M03 | V1 |
| F040 | Typed scanner, unknown baseline, rescan | M04 | V1 |
| F050 | Watch, bookmark, timeseries | M05 | V1 |
| F060 | Snapshot & diff | M06 | V2 |
| F070 | Structure & address-path validation | M07 | V2 |
| F080 | Disassembly and byte patterns | M08 | V2 |
| F090 | Static import & symbol resolution | M09 | V2 |
| F100 | ETW timeline, counters | M10 | V2 |
| F110 | UI/memory/event correlation | M11 | V2 |
| F120 | Project storage, export, AI context | M12 | V1–V3 |
| F130 | Authorized automation QA bridge | M13 | V3 |
| F140 | WPF shell, UX | M14 | V1–V3 |
| F150 | Fixture, CI, test suites | M15 | Nền tảng |
| F160 | AI providers, debug/reverse assistant, AI export reports | M16 | V3 (mock POC earlier) |

## 5. Quality attributes
- Đúng: phép đọc fail không biến thành 0; phân biệt unreadable, stale, partial, type mismatch.
- Phản hồi: thao tác UI không block, hiển thị tiến độ, cancel, giới hạn tài nguyên (mục tiêu đo trong 08).
- Độc lập: module test bằng fake; public contracts có version.
- Minh bạch: source + observedAt + target identity + evidence level. Không claim kết quả suy đoán là confirmed.
- Privacy: local-first, export có preview/redaction, retention, delete, disk quota.
- Accessibility: keyboard, focus, DPI per-monitor, scalable text, màu trạng thái luôn kèm label, không dựa duy nhất vào màu.
- UX: không có chức năng giả. Chưa khả dụng thì disabled và ghi lý do.
