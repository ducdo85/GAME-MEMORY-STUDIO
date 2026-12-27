# GAME MEMORY STUDIO (GMS)
## Bộ đặc tả kỹ thuật & hướng dẫn điều phối nhiều AI — V1.4 FINAL HANDOFF
**Ngày soạn:** 27/12/2026 | **Trạng thái:** đề xuất để khởi động dự án, chưa phải mã nguồn đã chạy.

## Mục đích
Xây dựng công cụ Windows thống nhất việc khám phá tiến trình, tìm dữ liệu bộ nhớ, quan sát sự thay đổi theo thời gian, xác định nguồn gốc dữ liệu, quan sát sự kiện hệ thống và liên kết với phân tích mã máy. Phần xuất dữ liệu giúp phát triển ứng dụng tự động hóa kiểm thử trên game/app của chính người dùng hoặc môi trường có quyền nghiên cứu. Không tái tạo giao diện hoặc mã nguồn của phần mềm khác. Không bao gồm sửa bộ nhớ, vượt bảo vệ/anti-cheat, chèn DLL, hook trái phép, driver kernel, điều khiển game trực tuyến trái quy định hay packet manipulation. Mọi demo dùng chương trình mẫu tự viết, dữ liệu giả lập.

## UI FREEZE — đọc trước khi giao nhóm
Bản này bao gồm **UI starter WPF thực tế dạng prototype** và bản HTML preview 22 màn hình, chung manifest control IDs. Người dùng duyệt layout, G08 duy nhất viết XAML/viewmodels/presenter/UI adapters. Các AI nghiệp vụ chỉ viết service/engine/data, không sửa UI. G00 giữ route/contracts. Xem ui-starter/README.md, design/UI_DESIGN_SPEC.md và UI_BINDING_MATRIX.md, mở preview HTML local. Windows WPF chưa chạy thực tế trong môi trường hiện tại.
## Bắt đầu theo nhóm (FINAL)
Đọc START_HERE.md trước tiên nếu cần câu giao việc cho từng AI.
**Chỉ cần gửi toàn bộ bộ tài liệu/repository cho AI và chỉ định mã nhóm + work order, ví dụ G02 / WO-040-A. AI không được tự chọn nhóm.**
- Nguồn kiểm soát duy nhất: governance/group-registry.json (11 nhóm, 17 module, phạm vi file), governance/ui-routes.json (22 route), governance/assignment.template.json.
- agents/G00.md đến agents/G10.md là phiếu nhóm riêng; đọc nhóm được giao. scripts/check_scope.py là guard mẫu để kiểm tra path; CI/Lead phải cấp ticket thực và enforce.
- docs/11_MULTI_AGENT_GOVERNANCE.md khóa cách làm việc, namespace, DI, contracts, UI, Git. docs/10_AI_GATEWAY.md đặc tả M16 tích hợp GPT/Claude/Gemini/Grok/Muse/Codex. 
- Hai mục đích AI riêng: các AI phát triển source theo nhóm; AI trong phần mềm phân tích/debug qua API được cấp key, có consent. GMS dùng local không cần AI. M16 phát triển mock trước, không ảnh hưởng Scanner.
- **Không có nhóm được tự nhận**; mọi registry entry unassigned. Chủ dự án/Lead phải xác nhận ticket, base commit, contract hash, phạm vi.
- V1.4 giữ M00–M16, khóa UI và bổ sung QuickInspect. FINAL_READ_FIRST.md, group-registry, ui-routes, ui-extensions và plan.json là authority.

## Đọc theo thứ tự
| Tệp | Vai trò | Ai phải đọc |
|---|---|---|
| AGENTS.md | Luật chung, quy ước, cách bàn giao | Tất cả AI |
| docs/01_PRODUCT_SPEC.md | Yêu cầu sản phẩm, luồng UX, phạm vi phiên bản | Tất cả |
| docs/02_ARCHITECTURE.md | Kiến trúc solution, ranh giới bảo mật, DI, dữ liệu | Tất cả |
| docs/03_LIBRARY_CATALOG.md | Thư viện, package, giấy phép, nguồn chính thức, POC | Tất cả |
| contracts/01_CONTRACTS.md | Hợp đồng kiểu dữ liệu, service, lỗi, vòng đời | Tất cả trước khi viết |
| contracts/evidence.schema.json | JSON Schema mẫu dùng chung cho xuất quan sát | M08, M12, M13, QA |
| contracts/evidence.example.json | Ví dụ dữ liệu giả lập đúng schema | M12, M13, QA |
| docs/04_CORE_MODULES.md | M00–M05: nền tảng, target, picker, read, scan, watch | AI phụ trách, QA |
| docs/05_ANALYSIS_MODULES.md | M06–M09: snapshot, structure/path, ASM, symbols/static | AI phụ trách, QA |
| docs/06_MONITOR_CORRELATION.md | M10–M12: ETW, correlation, export/project | AI phụ trách, QA |
| docs/07_AUTOMATION_UI.md | M13–M14: bridge kiểm thử và UI | AI phụ trách, QA |
| docs/08_TESTS_RELEASE.md | M15: bộ test, demo, tiêu chí, phát hành | Tất cả |
| work-orders/01_ASSIGNMENT.md | Phụ thuộc, thứ tự, chia việc, prompt AI | Điều phối |
| work-orders/02_TASK_TEMPLATE.md | Phiếu giao việc, mẫu review, báo cáo | Tất cả |
| docs/09_ROADMAP_RISKS.md | Roadmap, quyết định kiến trúc, rủi ro | Chủ dự án |
| docs/10_AI_GATEWAY.md | M16 provider keys, AI debug/reverse assistant, tool broker | G10 + G00 |
| contracts/02_AI_CONTRACTS.md | AI provider-neutral DTOs & ports | G10 + G00 |
| contracts/ai-report.schema.json + example | Wire report AI, ví dụ fixture | G10/G06/G09 |
| docs/11_MULTI_AGENT_GOVERNANCE.md | Chuẩn nhóm, naming, route, Git, gates | Tất cả |
| governance/group-registry.json + ui-routes.json | Ownership/route chuẩn máy đọc | Tất cả |
| governance/assignment.template.json + CODEOWNERS.template | Phiếu giao và review template | G00 |
| agents/G00.md – G10.md | Scope cụ thể của nhóm | Nhóm được giao |
| scripts/check_scope.py | Guard mẫu kiểm path/route/ID; không phải sandbox | G00/G09 |

## Điểm chốt
1. GMS là **công cụ phân tích**; chương trình Auto là **dự án tiêu thụ dữ liệu độc lập**. Kênh điều khiển chỉ dành cho API/fixture được cấp quyền.
2. Windows 11 x64, C# WPF + .NET 10 LTS, mặc định host x64; CPU target x86/x64. Không cần C++ ở V1.
3. Dùng Win32 API và thư viện OSS đã có. Phân tích bộ nhớ chỉ đọc qua một backend duy nhất. Không giả định kích thước con trỏ theo host.
4. Window Picker không có khả năng thần kỳ ánh xạ pixel → địa chỉ mã máy. Phải thể hiện cấp độ bằng chứng.
5. Mỗi feature có định danh, phiên bản contract, test ID, owner group duy nhất. Cấm tự chọn nhóm hoặc thay contracts tùy ý. Tất cả UI (shell + feature pages) thuộc G08, không cấp quyền XAML cho nhóm nghiệp vụ.
6. Phiên bản package chính xác phải chốt trong POC 0 sau khi restore/build trên Windows; không dùng package version trôi nổi. Tài liệu này không tuyên bố đã kiểm thử thực tế.

## Khởi động nhanh cho AI điều phối
Tạo repository mới, chép toàn bộ bộ tài liệu vào root, giao G00/M00 + G09/M15 harness trước, freeze runtime Contracts v1.4, rồi phân công theo từng work order. Tất cả AI đọc AGENTS.md và hợp đồng trước. Mỗi module độc lập có mock/fake, test và handoff, sau đó mới kết nối UI.

**Quy tắc ưu tiên:** chính sách phạm vi > contract đã freeze > ADR đã duyệt > yêu cầu module > đề xuất triển khai. Nếu có xung đột, tạo RFC và dừng thay đổi public interface.

## Quick Inspect, Repeat Verification & Capture
Read docs/13_QUICK_INSPECT_EVIDENCE.md. Open ui-starter/preview/Game_Memory_Studio_QuickInspect_v1.3.html: interactive synthetic fixture, follow/pin HUD synced with inspector, record Before/After for 3 trials with one negative control, Capture local demo JSON. It does not inspect live processes or send data. Windows HUD, actual capture and trial engine are specifications, not implemented in GMS. M02/M04/M11/M12/M14 extended; 17 modules/11 groups/22 routes unchanged.
