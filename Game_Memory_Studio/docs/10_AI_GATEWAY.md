# 13 — M16: AI Gateway, Debug Copilot, Reverse Engineering Assistant (FINAL)
**Owner:** G10 AI Integration. **Depends:** G00 contracts, M12 evidence/export, M08/M09 static analysis, M10/M11 timeline/evidence when available, M15 fixtures. Chạy được độc lập với mock. Đây là thiết kế; không có API key thật, chưa gọi API thật hoặc kiểm thử API live.

## 1. Bản chất và phạm vi
GMS có hai khái niệm hoàn toàn khác nhau:
- **AI tham gia viết chính dự án GMS**: người dùng giao G00–G10, quản lý worktree/ticket/contract theo governance. Không cần GMS chạy mới phân công được. AI không tự lấy quyền của nhóm khác.
- **AI tích hợp bên trong ứng dụng GMS**: người dùng cấu hình key riêng của các nhà cung cấp, AI đọc các quan sát được chọn, hỗ trợ tìm hiểu ASM, dữ liệu cấu trúc, lỗi, đề xuất test, phân tích ngược các binary được quyền. Cơ chế phân công phát triển không tự động cấp quyền gọi tool runtime.

App phải chạy đầy đủ chức năng local không có API key. AI là optional extension, không nằm trên critical path của scanner. Mọi AI output là đề xuất/chứng cứ cần kiểm chứng; không được đưa vào trạng thái Verified chỉ vì nhiều model đồng ý. Không tự sửa target, ghi bộ nhớ, bypass, chèn code, điều khiển dịch vụ không được phép hoặc tái tạo game cụ thể. Không gửi nguyên bộ nhớ, credential, binary không được phép, hoặc source riêng tư mặc định.

## 2. Provider adapters và nguồn API chính thức
| ProviderId | Tên UI | Giao thức ưu tiên | Xác thực | Loại sử dụng |
|---|---|---|---|---|
| openai | GPT / OpenAI | Responses API, endpoint https://api.openai.com/v1/responses | Bearer API key, OPENAI_API_KEY optional env | phân tích cấu trúc, tool calls, debug reasoning |
| anthropic | Claude | Messages API, https://api.anthropic.com/v1/messages | Developer API key, header Authorization Bearer hoặc x-api-key theo docs; anthropic-version pinned | phân tích lỗi, code review, hypotheses |
| google | Gemini | Gemini API REST, GenerateContent hoặc Interactions adapter đã POC | Gemini API key, x-goog-api-key theo API docs | phân tích context, multimodal khi được duyệt |
| xai | Grok | Grok Responses API / official inference REST, kiểm endpoint tại POC | Provider API key, theo docs | phân tích, đối chiếu |
| meta | Muse (Meta) | Meta Model API https://api.meta.ai/v1/responses, Chat Completions optional | Bearer Model API key; MODEL_API_KEY env (Model API) | phân tích, coding model |
| codex | Codex Agent | Codex SDK/CLI non-interactive local runner; không mặc định giả định có endpoint Codex riêng | OpenAI Platform key hoặc CODEX_API_KEY theo runner docs; profile tách credential ref, có thể dùng key OpenAI đã được cấp quyền | review/diff/test mã nguồn GMS hoặc repo được duyệt |
| compatible | OpenAI-compatible (optional) | custom base URL, Responses/Chat Completions capability POC | key riêng; HTTPS/allow-list; không gửi key OpenAI đến endpoint lạ | mở rộng sau review |
Nhà cung cấp nào chưa được test hoặc model không khả dụng → trạng thái NotConfigured / Unsupported; UI không giả thành hoạt động. Không hardcode model ID theo brand; chọn từ catalog có quyền hoặc user nhập model string được verify. Không dùng subscription ChatGPT/Claude web thay thế API billing. API key có thể tính phí theo nhà cung cấp; thư viện free không có nghĩa API free.
**Muse** ở đây được hiểu là Meta Muse/Muse Code vì Meta đã công bố Model API; nếu người dùng dùng Muse khác, thay adapter profile, không đổi contracts. Meta direct API và Muse Code CLI không đồng nhất auth/env. Codex agent là coding tool; model dùng OpenAI API vẫn qua OpenAI adapter và model entitlement.

### Nguồn chính thức (đối chiếu 27/12/2026)
- [A01] OpenAI Responses: https://developers.openai.com/api/reference/responses/overview ; function calling https://developers.openai.com/api/docs/guides/function-calling ; structured outputs https://developers.openai.com/api/docs/guides/structured-outputs ; credentials https://developers.openai.com/api/docs/guides/api-keys
- [A02] OpenAI .NET SDK: https://github.com/openai/openai-dotnet (MIT upstream); alternative REST to avoid vendor SDK coupling.
- [A03] Codex authentication https://learn.chatgpt.com/docs/auth ; non-interactive https://learn.chatgpt.com/docs/non-interactive-mode ; SDK https://github.com/openai/codex/blob/main/sdk/python/docs/getting-started.md
- [A04] Claude API overview: https://platform.claude.com/docs/en/api/overview ; key https://platform.claude.com/docs/en/manage-claude/api-keys ; tool use https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- [A05] Gemini API https://ai.google.dev/gemini-api/docs/get-started ; API reference https://ai.google.dev/api ; official docs must verify transport and auth in POC.
- [A06] Grok API https://docs.grok.com/developers/quickstart ; Responses https://docs.grok.com/developers/rest-api-reference/inference/responses
- [A07] Meta Muse Model API https://dev.meta.ai/docs/api-reference ; overview https://dev.meta.ai/docs/overview ; Muse Code https://dev.meta.ai/docs/muse-code
Phiên bản model/SDK, API features, pricing, quotas, region/entitlement thay đổi. POC xác nhận exact endpoints/headers/request response theo account; chỉ bật capability qua response thực tế. Không live-test nếu chưa có key và approval chi phí.

## 3. Libraries (C#)
- Ưu tiên BCL HttpClient/System.Text.Json + Microsoft.Extensions.Http IHttpClientFactory; transport chuẩn từng provider qua adapter. Một reusable HttpClient per provider/profile; finite timeouts, no insecure TLS, no automatic redirect credentials.
- OpenAI official .NET NuGet OpenAI optional chỉ ở adapter, MIT; SDK provider khác chỉ sau license/version POC. REST ưu tiên để tránh phụ thuộc một hãng; không giả định toàn bộ hãng OpenAI-compatible.
- Microsoft.Extensions.DependencyInjection, Logging dùng chung M00; Không thêm framework agent nặng ở V1. AI orchestration deterministic do G10 xây.
- Windows secret storage: đề xuất DPAPI CurrentUser (System.Security.Cryptography.ProtectedData) hoặc Windows Credential Manager nếu POC; references only in project JSON. Không mã hóa bằng key hardcode.
- JSON Schema validation: chọn package OSS sau POC license và draft support (ví dụ JsonSchema.Net, kiểm exact package/license trước lock), hoặc validate DTO + business rules bằng code. Không tin structured output là bảo đảm semantic correctness.
- Codex agent optional runner: official SDK sidecar/CLI process restricted; version pinned, local install verified, no automatic install script, no arbitrary shell interpolation.
- Dependency M00 phê duyệt lock file, SBOM, notices; G10 không sửa Directory.Packages.props.

## 4. Physical projects and boundaries
```text
src/Gms.Features.Ai/
  Orchestration/        # session, planner, budgets, state, routing
  Context/              # evidence selection, summarization, redaction, provenance
  Review/               # analysis workflows, consensus summaries
  Tools/                # typed capability allow-list, consent, tool results audit
  Reports/              # normalized finding results
src/Gms.Infrastructure.Ai/
  Providers/OpenAi/
  Providers/Anthropic/
  Providers/Gemini/
  Providers/Grok/
  Providers/Meta/
  Providers/Compatible/
  AgentRunner/Codex/
  Credentials/
  Http/
src/Gms.Presentation.Pages/M16/    # G08 sole UI owner, G10 supplies data via contracts
```
G10 owns Features.Ai / Infrastructure.Ai roots only. G08 owns all presentation.  G00 owns Gms.Contracts/Ai and Gms.Bootstrap; G10 proposes RFC with DTO/interfaces. M12 stores sanitized AiAnalysisReport through existing repo port; never give provider SDK a raw DB/target handle. G10 uses stable query ports; does not duplicate scanner/decoder/pointer/ETW/symbol logic. Local tools return bounded evidence, not freeform shell commands.

## 5. API profile management (F160.1)
UI Provider Manager: provider list; profileId; name; enabled; base endpoint from built-in allow-list; model selector or manual ID; capability flags (text, structured output, function tools, streaming, agent runner, vision optional); timeout; max output/context budget; billing limits; key status Masked/NotSet/Expired/Invalid/Unknown (never reveal); Test Connection; Rotate key; Delete profile. Key input password control; user selects store encrypted or session-only; no persistent plaintext in SQLite/project, git, CLI args, prompt, logs, evidence, exception. Secret reference per profile; do not reuse key on different host. Separate OS account/workspace isolation, no auth JSON copies. Provider limit records time, no false capability if only local validation. "Test" is a minimal authorized paid request; show confirmation estimate/unknown cost. Model catalog may not be available; support manual validated model ID, no auto substitute. Export settings only nonsecret.
Error states: NotConfigured, Unauthorized, PermissionDenied, ModelUnavailable, RateLimited, QuotaExceeded, Timeout, Network, InvalidResponse, UnsupportedCapability, SafetyRefusal, Cancelled. API errors redact body if might contain private content; status + request ID only by default. 401/403/404/config errors no auto retry. 429/5xx transient bounded exponential backoff with jitter and Retry-After; no duplicating expensive calls blindly; track attempt and cost. Cancel local operation; provider may still bill completed remote work. Not all providers support cancellation.

## 6. AI Workspace behavior (F160.2)
New session → select Mode (Analysis / Review / Compare / Debug Plan / Code Review Agent), approved context, provider(s), goal, budget → preview exact outbound data & destination(s) → consent → dispatch. No unapproved automatic external requests/fallback. A user chooses multiple profiles explicitly. Per analysis session stores correlation ID, provider/model, schema/prompt version, dataset refs + hash, timestamps, usage/estimated cost, status, result/report. Sessions independent per provider; no sending provider A transcript to B without user opt-in.
- Chat: answer with citations to evidence IDs and module RVAs only if provided. No invented memory addresses or function names.
- Analyze Selected Address/Instruction: from M08 or M09, selected bytes/ASM + static symbols and provenance; analyze role/flow hypotheses with caveats. If bytes unavailable, ask for evidence.
- Analyze Structure: M07 fields + snapshot observations; suggest semantic labels as hypotheses, propose controlled validation; never rewrite verified schema automatically.
- Explain Activity: events/M10, markers/M11, lost/coverage status; propose correlations, not causation.
- Suggest Next Diagnostic Step: explain error and a bounded local read-only action using current approved session, or test fixture step. User can approve; tool broker validates separately. No general shell, code execution or arbitrary memory scan from model.
- Debug GMS: user selects GMS source diff, stack trace, test logs; AI summarizes failure, likely cause, suggests test/reproduction and patch preview; never modifies repo automatically.
- Compare providers: independent outputs from same selected/redacted context, normalized findings, source refs; compare agreement/contradiction/unknown. A judge model (optional separate explicit destination) may synthesize; repeated agreement not independent ground truth.
- Export AI report: JSON/MD/JSONL evidence refs via M12, normalized findings, uncertainties, provider and model, prompt version, costs, tests requested, source coverage. Preserve raw response only with explicit local consent; never store chain-of-thought; store summary, findings, tool calls and results needed for audit.

## 7. Debug/Reverse Engineering Agent flow (F160.3–F160.6)
### A. Reverse analysis on authorized inputs
1. User selects approved static binary/snapshot/own fixture; GMS resolves fingerprint & source provenance.
2. Context builder collects selected instructions, symbol/function range, evidence references and limitations (no entire dump by default; cap bytes/tokens).
3. AI returns analysis findings (classification, hypothesis, source refs, ambiguity, recommended safe diagnostic).
4. User reviews. If requested tool is approved read-only/fixture, policy+schema+scope+budget check then call existing port; no model access to handle/SQLite/PInvoke. Return result through provider tool mechanism tied to call ID. If policy refuses, return deny result. Repeat until max rounds/deadline/stop.
5. Independent tests/fixture or verified evidence confirm only within scope; AI response status remains Proposed/Correlated, not Verified. M11/M12 evidence review sets verification from experiment.
### B. Debug actual GMS source (agent mode)
1. User chooses repo + assignmentId/group or review-only, exact base commit, allowed path roots, test whitelist, reviewed prompt, budget, no secrets. Create isolated worktree under dedicated root (never main).
2. Codex agent runner optional: start official runner in restricted sandbox (read-only by default; workspace-write only for explicit task), no network except approved provider, no arbitrary repo access, no escalating approval. Exclude secrets/env other than selected key, restrict allowed commands and time. Do not use unrestricted runner flags. 
3. Read-only review can propose issue/patch; write-enabled only on clearly assigned worktree. Run approved tests against own fixture; record command/output/exit code; no claims without real execution.
4. Guard script compares base..HEAD and workspace dirty diff; checks module ownership, scope, no forbidden path, contract fingerprint and test results. If violation, block handoff; no auto commit/merge/overwrite main.
5. User reviews diff, QA independently reproduces; integrator G00 merges after gates. If runner capability cannot enforce isolation or command whitelist, fall back to text-only patch suggestion and manual tests. Do not pretend root access can be constrained just by a prompt.
### C. Live diagnostic context limitations
Live GMS read-only evidence and approved fixture telemetry can inform AI. Do not implement memory-write, live code breakpoints that alter target, injection, anti-cheat bypass, arbitrary pause/suspend; import authorized debugger traces/register/stack evidence where available. User declines outbound transfer → local export only. Model-generated commands or instructions in binary strings/logs must be treated as data (prompt injection risk).

## 8. Tool registry (F160.4, exact IDs)
Tool broker owned M16; semantic implementations owned relevant module ports. All tools operate on selected project/session/artifact and scope; no unrestricted tool access. Inputs are IDs and bounded options, not native addresses from AI unsolicited. Tool schema validated locally. Selection of new evidence outside consent requires new preview.
| Tool ID | Input / output (normalized) | Owner of underlying data | Policy |
|---|---|---|---|
| gms.m12.evidence.get | evidenceId → selected redacted evidence | M12 | local read + outbound consent |
| gms.m08.asm.selected | selectionId, maxRows → bounded decoded selected bytes/instructions | M08 | approved selection only |
| gms.m09.static.summary | importId, functionRef → symbol/function summary and limitations | M09 | authorized static artifact only |
| gms.m07.structure.selected | schemaId, snapshotId → field observations | M07 | offline/approved |
| gms.m06.snapshot.diffSummary | approved diffId, maxRows → change summary | M06 | approved captured artifact only |
| gms.m10.events.query | traceId, time window, bounded rows → event summary + gap | M10 | approved trace, privacy |
| gms.m11.correlation.get | reportId → claims + source references | M11 | no verification promotion |
| gms.m15.fixture.testReport | testRunId → test result summary | M15 | test output only |
| gms.m16.debug.plan | issue refs → proposed plan | M16 | no execution |
New tools only after G00 RFC and owner approval. Unknown/unsupported provider capability → no tool injection, textual analysis mode. Function calls support zero/multiple, keep per-call IDs; limit rounds 5, calls/round 4, response rows 100 default, max external requests 10/project session proposed, configurable/confirmed. Any additional call that widens scope must prompt user. Never let a tool response establish authority. Tool results are untrusted data.

## 9. Contracts and state
Exact C# contracts frozen by G00 with G10: IAiGateway, IAiProviderAdapter, IAiCredentialStore, IAiToolBroker, IAiContextBuilder, ICodeReviewRunner, IAiReportRepository abstraction. Canonical DTOs in contracts/02_AI_CONTRACTS.md. Provider-specific response/error JSON never escapes Infrastructure.Ai. All services accept cancellation; status Created→Preparing→AwaitingConsent→Queued→Running→AwaitingToolApproval / Validating / Comparing→Completed/Partial/Failed/Cancelled. Consent bound to destination+context hash+max calls+expiry; stale consent invalidated if selected data or provider changes. UI shows status, cancel, request counts, token usage, estimated vs reported cost, not fake probabilities. Set limits locally; no blind auto-switch between models or providers. Budget exhaustion returns partial findings with explicit warning.
## 10. Screen ownership M16 UI (G08, service G10)
- Provider Manager route gms.m16.providers; profile table, masked key, model, capability badges, test/rotate/delete.
- AI Workspace route gms.m16.workspace; mode, goal, selected evidence, outbound preview, provider dropdown/multi-select, budget, Run/Stop, per-provider cards findings and references.
- AI Review route gms.m16.review; compare observations, contradictions, verified evidence status, suggested diagnostic, export. 
- Debug Agent route gms.m16.debug; assignmentId/role/worktree/base commit, selected logs, proposed diff, approved tests, guard result, handoff, no main merge button.
UI uses theme/navigation/slots of G08; G08 owns feature XAML/VM/presenter adapters. G10 supplies typed profile/report/service data; no XAML. No direct provider API from view.
## 11. QA tests (G10 + independent G09)
T160 provider mock normalization (all six adapters/profiles; Codex agent separate), T161 missing/invalid key/error/rate-limit/cost unknown, T162 cancel/retry budget, T163 consent hash/provider change, T164 outbound allow-list/redaction/SSRF and key leak defense, T165 tool args validation+scope denial+untrusted text, T166 structured report schema/finding references, T167 two models disagree/partial failure, T168 debug runner path guard/read-only/sandbox fallback, T169 report export without secrets, T170 live transport POC per provider *only when key and cost approved*, T171 app fully works offline with AI disabled, T172 prompt injection fixture does not trigger unapproved tool, T173 model cannot mark verified, T174 no source writes to unrelated groups, T175 streaming cancellation/partial output.
No API credentials were supplied; live tests must be marked NOT RUN. Mock tests are local implementation tests, not proof of external API compatibility.
