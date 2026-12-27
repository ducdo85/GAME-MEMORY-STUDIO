# AGENTS.md — quy ước bắt buộc cho mọi AI thành viên

## FINAL UI freeze — ưu tiên cao
G08 độc quyền toàn bộ XAML/theme/style/layout/feature pages, G00 độc quyền contracts/route manifest. Nhóm nghiệp vụ không tạo/sửa UI dưới bất kỳ path nào. Các nhóm chỉ thực hiện service/engine/domain DTO behavior, cung cấp mock/test result và mapping đã thống nhất. UI prototype trong ui-starter; G08 chuyển thành production adapter sau khi Windows build/render và người dùng duyệt. Xem docs/12_UI_FREEZE.md. FINAL_READ_FIRST.md và registry thay mọi mô tả cũ cho feature group tự làm XAML.
## 0. BẮT BUỘC nhận nhóm (FINAL)
Đọc governance/group-registry.json, governance/ui-routes.json, docs/11_MULTI_AGENT_GOVERNANCE.md và agents/Gxx.md. Không bắt đầu code nếu chưa có chỉ định nhóm G00–G10 và work order/ticket; tuyệt đối không tự chọn nhóm/chồng chéo. Read whole repo, write only ticket subset of group paths. Registry là authority; group ID độc lập hãng AI. Chỉ G00 cấp ticket/đổi manifest sau duyệt. Tách worktree, review-only không sửa. Check scope trước bàn giao; CI kiểm bằng trusted registry/base. Feature UI + shell G08 sở hữu, G00 sở hữu bootstrap và contracts. Không chỉnh shared types/routes/DI root ngoài nhóm. M16 network provider chỉ sau consent, API key trong secret store, không prompt/log/export.
## 1. Đọc và hiểu
- Đọc README, docs/01–03, contracts/01_CONTRACTS, module card được giao, docs/08, work-orders.
- Tóm tắt lại đầu vào/đầu ra, dependencies, các trường hợp biên; ghi assumptions trên work order. Không viết ngay khi chưa xác định contract.
- Không tự ý mở rộng phạm vi không liên quan. Không sửa source ngoài ownership nếu chưa được điều phối phê duyệt.
- Tất cả mã phải nguyên bản hoặc có quyền sử dụng; không chép UI, proprietary code, assets hay địa chỉ thực tế từ game khác.
- Chỉ dùng target có quyền phân tích và dữ liệu fixture tự viết. Không bypass hệ điều hành, bảo vệ game, ACL, anti-cheat; không tự nâng quyền hoặc yêu cầu tài nguyên vượt phạm vi. Không thiết kế patch/inject/cheat/freeze hay auto cho dịch vụ không được phép.

## 2. Kiến trúc
- Contracts là dependency thấp nhất. Core không reference WPF, SQLite, OS native trực tiếp. Infrastructure implement interfaces.
- Chỉ Gms.Infrastructure.Windows có Win32 bindings được duyệt, sau lời gọi AuthorizationPolicy. Không có P/Invoke lặp ở module khác.
- Public contract dùng immutable record/classes; DTO không lưu handles, UI objects, pointer host; địa chỉ ulong + TargetArchitecture.
- Mọi operation I/O dài có CancellationToken; call async không block UI; không dùng async void ngoài event handlers.
- Không nuốt exception, không trả zero thay cho missing, không giả lập kết quả thành dữ liệu thực. Expected errors trả Result; fatal errors ghi log có correlation ID.
- Không dùng mutable global state. DI qua constructor; composition root duy nhất ở Gms.Bootstrap (G00), Gms.App (G08) gọi bootstrap. Không ServiceLocator.
- Địa chỉ lưu dạng hex string có width thích hợp trong JSON; mọi phép tính offset kiểm tra overflow. PointerSize = 4/8 theo target.
- Dữ liệu gắn session ID + process start identity + binary fingerprint + thời gian; địa chỉ cũ không được dùng tiếp Session khác.
- Read-only nghĩa là không có API ghi vào target. Thao tác được kích hoạt chỉ qua fixture hoặc API được chủ sở hữu cấp quyền; module automation không truy cập memory raw để ra lệnh.
- Ưu tiên localhost/offline. Không gửi snapshot, đường dẫn, username hoặc dữ liệu thô ra ngoài mặc định; M16 chỉ gửi context đã preview/redact/consent đến provider được chọn.

## 3. Workflow repository
- Main luôn build được; 1 worktree riêng / 1 assigned group + task ID. Ví dụ feature/M04-read-memory, test/M15-scan-fixture.
- Cấm commit DLL/binary lạ, file dump thực, token, secrets, PDB không được cấp quyền. File fixture tạo từ source hoặc seed public.
- Tạo commit nhỏ, prefix Mxx/Txxx. Không đổi .sln, global.json, Directory.Packages.props, Contracts, migration chung nếu ngoài quyền.
- Public API thay đổi chỉ sau RFC: mô tả breaking change, người tiêu thụ, migration, tests, release note. ADR ghi kết luận; nếu không được duyệt, giữ contract.
- Chỉ G00/M00 thay dependency chung hoặc cấp quyền qua PR. Package phải có nguồn, version, license, transitives, audit.
- Không merge code giả/mock vào đường chạy production. Test mode có banner và provider rõ ràng.
- Build + unit test + integration test cần Windows nếu động chạm Win32/WPF; không tuyên bố đã chạy nếu chỉ build tĩnh hay chạy trên Linux.

## 4. Definition of Done
- [ ] Feature IDs đầy đủ; module code đúng ranh giới.
- [ ] Happy path + thao tác lỗi + cancellation + dispose + target exit/change + race/reentrancy liên quan.
- [ ] Không đọc ngoài vùng hợp lệ; dữ liệu thiếu được đánh dấu.
- [ ] Project và solution build sạch, nullable warnings xử lý, analyzer không thêm lỗi.
- [ ] Unit test không gắn chương trình của bên thứ ba; integration với fixture tự viết.
- [ ] Test có kết quả thật và mô tả môi trường; benchmark ghi máy, dataset, build mode.
- [ ] Logging hoạt động và không để lộ dữ liệu raw mặc định.
- [ ] README module ghi API, usage, cảnh báo, config, limitations, examples.
- [ ] Bàn giao file diff, test summary, dependencies, contract version, issues; không tự tuyên bố 100% chính xác.

QuickInspect additions: read docs/13_QUICK_INSPECT_EVIDENCE.md; no claim pixel→address/function; read-only trial comparisons using fixture action, no memory writes or hidden focus interception; local captures only approved scope and consent for screenshot/AI. No new groups or XAML owner.
