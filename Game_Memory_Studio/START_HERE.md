# BẮT ĐẦU — gửi cùng một bộ dự án cho mọi AI
## Chủ dự án
1. Gửi ZIP đầy đủ cho AI Lead: "Bạn là G00, thực hiện WO-000. Đọc toàn bộ dự án và tạo code skeleton, Contracts freeze, registry, fixture ports, CI scope checks. Chưa triển khai các nhóm khác."
2. G00/G09 thống nhất C# contracts, exact package versions, base commit + API baseline hash; G00 tạo ticket cho từng nhóm. Quyết định các ADR, scope và start gate. Chỉ sau đó giao code song song.
3. Tất cả AI khác nhận cùng repo/DevKit, chỉ thay câu giao việc. Ví dụ "Bạn là G02, thực hiện WO-040-A theo agents/G02.md. Không tự chọn nhóm hoặc thay contract. Dùng ticket/base đã cung cấp."
4. Mỗi nhóm trả commit/diff trong worktree riêng, build/test thật, báo issue/RFC thay vì sửa module khác. G00 merge; G09 kiểm thử; G08 review UI.
5. AI trong ứng dụng là M16/G10 riêng, cần API key của user *không gửi vào chat/code*. App local vẫn sử dụng khi chưa cấu hình AI. Configure provider key qua UI secret store sau khi được triển khai; G10 mock trước, live POC chỉ với key và đồng ý chi phí.

## Bảng câu giao nhóm
| Giao cho AI | Câu lệnh |
|---|---|
| G00 | Bạn là G00, làm WO-000: nền tảng/Contracts/CI/DI. |
| G01 | Bạn là G01, làm WO-010 trước, sau đó WO-020/030 theo ticket. |
| G02 | Bạn là G02, làm WO-040-A: Scanner với mock reader; không sửa M03. |
| G03 | Bạn là G03, làm WO-060 trước, sau đó WO-070. |
| G04 | Bạn là G04, làm WO-080 trước, sau đó WO-090. |
| G05 | Bạn là G05, làm WO-100 trước, sau đó WO-110. |
| G06 | Bạn là G06, làm WO-120-A: project/export. |
| G07 | Bạn là G07, làm WO-130: fixture QA bridge. |
| G08 | Bạn là G08, làm WO-140-A: toàn bộ UI từ ui-starter; G08 sole visual owner, không sửa domain. |
| G09 | Bạn là G09, làm WO-015-A: fixture/test oracle. |
| G10 | Bạn là G10, làm WO-160-A trước: mock provider contracts & AI profile. |

Mỗi câu không tự cấp quyền sửa toàn bộ nhóm/WO; coordinator cấp ticket cụ thể. Đây là kế hoạch/tài liệu chưa có source solution. G00 chọn layout code repo đúng registry, đặt scripts/check_scope.py trong scripts/guards/ khi triển khai, copy governance registry và agents vào repo; quản lý versions, schema/API contract hash, guard CI.

## FINAL UI duyệt trước source
Mở ui-starter/preview/Game_Memory_Studio_UI_Preview.html. G08 chạy prototype Windows, nhận feedback và đóng băng UI manifest/chỉ số thiết kế. G00 khóa Contracts và control/action semantics. G01–G07/G10 chỉ phát triển chức năng trả dữ liệu, không tạo XAML. Sau khi G08 chuyển mock adapter sang typed ports, G09 E2E/DPI kiểm tra.

QuickInspect: read docs/13_QUICK_INSPECT_EVIDENCE.md and preview QuickInspect demo before assigning WO-000-B, WO-020-B, WO-040-C, WO-110-B, WO-120-D, WO-140-E and WO-015-F. User approves HUD/trial UI; G00 freezes contracts; all features stay read-only and authorized fixture.
