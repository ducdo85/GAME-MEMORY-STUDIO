# AI Contracts v1.1 — normalized, provider independent
Freeze with G00 in P0; this is a design spec, not implemented C# library. Names below reserved exclusively for Gms.Contracts.Ai (public DTOs) and Gms.Features.Ai (implementation).
| Type | Required fields | Notes |
|---|---|---|
| AiProviderProfile | profileId Guid, providerId string, displayName, endpointProfileId, modelId, capabilities[], secretReferenceId?, enabled, budgets | secretReferenceId opaque; no API key in DTO, logs/export |
| AiProviderCapabilities | text, structuredOutput, toolCalling, streaming, agentRunner, vision, verifiedAt?, status | provider/model/version specific |
| AiContextItem | id, kind, evidenceRefs[], source, fingerprint?, time, contentSummary, sha256, redactionLevel | bounded selected approved content |
| AiRequest | analysisId, profileId, mode, question, contextRefs[], requestedSchemaVersion, promptVersion, maxOutputTokens, budget, consentId | no raw handle or secret |
| AiConsent | id, destination profile IDs, contextHash, allowedToolIds[], approvedAt, expiry, maxCalls, budget, scopeId | invalidated by destination/context change |
| AiBudget | maxCalls, maxRounds, maxInputTokens, maxOutputTokens, maxEstimatedCost?, currency?, deadlineUtc | cost unknown explicitly |
| AiFinding | id, title, explanation, evidenceRefs[], stage, contradictions[], limitations[], suggestedDiagnostic? | AI cannot set verified |
| AiToolCall | id, providerCallId, toolId, argumentJson, consentId, analysisId, requestedAt | local validation |
| AiToolResult | callId, status, resultRef?, summary?, error?, source, observedAt | normalized |
| AiUsage | inputTokens?, outputTokens?, cachedTokens?, reportedCost?, estimatedCost?, currency?, pricingSourceAt?, requestId?, attempts | unknown null, not zero |
| AiAnalysisReport | schemaVersion, analysisId, providerId, modelId, inputHash, createdAt, findings[], limitations[], toolAuditRefs[], usage, status, promptVersion | no raw reasoning trace or credential |
| AiComparisonReport | id, analysisIds[], agreement[], contradiction[], insufficient[], synthesis?, limitations[] | judge not ground truth |
| CodeReviewRequest | assignmentId, groupId, repositoryRef, baseCommit, worktreeRef, mode, paths[], selectedLogs[], permittedTestIds[], budget, consentId | no arbitrary command string |
| CodeReviewResult | id, status, findingRefs[], patchArtifactRef?, diffSummary, guardResult, testResults[], limitations[] | patch proposed only |
| AiError | code, providerCode?, requestId?, message, retryable, redactedDetails? | redact request/response |
Enums: AiMode Analysis / DebugPlan / CodeReview / Compare; AiStatus Created, Preparing, AwaitingConsent, Queued, Running, AwaitingToolApproval, Validating, Comparing, Completed, Partial, Failed, Cancelled; AiFindingStage Proposed, Correlated, Insufficient, Rejected.
## Service ports (indicative typed async interfaces)
```csharp
IAiGateway
  Task<Result<Guid>> BeginAsync(AiRequest request, ct)
  IAsyncEnumerable<AiProgress> ObserveAsync(Guid analysisId, ct)
  Task<Result<AiAnalysisReport>> GetReportAsync(Guid analysisId, ct)
  Task<Result<Unit>> CancelAsync(Guid analysisId, ct)
IAiProviderAdapter
  string ProviderId { get; }
  Task<Result<AiProviderCapabilities>> ProbeAsync(ProbeRequest request, ct)
  IAsyncEnumerable<AiStreamEvent> GenerateAsync(ProviderRequest request, ct)
IAiCredentialStore
  Task<Result<SecretReference>> StoreAsync(SecretInput input, ct)
  Task<Result<Unit>> DeleteAsync(SecretReference reference, ct)
  // resolve secret inside private transport only
IAiContextBuilder
  Task<Result<OutboundPreview>> PrepareAsync(ContextSelection selection, ct)
IAiToolBroker
  Task<Result<AiToolResult>> ExecuteApprovedAsync(AiToolCall request, ct)
ICodeReviewRunner
  Task<Result<CodeReviewResult>> RunApprovedAsync(CodeReviewRequest request, ct)
  Task<Result<Unit>> CancelAsync(Guid runId, ct)
IAiReportRepository
  Task<Result<Unit>> SaveAsync(AiAnalysisReport report, ct)
  Task<Result<AiAnalysisReport>> ReadAsync(Guid analysisId, ct)
```
- Adapters implement provider protocol. No provider SDK type in shared contracts. Shared Result/Error/Job from G00. Network only after consent. AI gateway cannot reference Windows memory adapter.
- Structured outputs vary: if unavailable text-only parse, schema validation and Partial. Model output cannot authorize a command, scope or transfer.
- Tools resolved from explicit list; exact IDs fixed. Check consent, input schema, budgets, provider call ID & idempotency. No arbitrary shell.
- Report schema is interchange subset; internal richer DTO add metadata only via RFC. Verify source refs exist or mark unresolved. Validate semantic rules in addition to JSON Schema. No credentials supplied; live tests NOT RUN.
