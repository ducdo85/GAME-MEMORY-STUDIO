# 04 — Contracts v1.1 (đề xuất để freeze)
Đây là hợp đồng thiết kế, không phải implementation hoàn chỉnh. M00 chuyển thành C# records/interfaces biên dịch được, tạo contract tests, review với owners trước freeze. Không đổi ý nghĩa trường hoặc signature một cách âm thầm.
## V1.1 mở rộng
M00/G00 duy nhất freeze C# contract. AI DTOs/ports tại contracts/02_AI_CONTRACTS.md. UI composition and routes governance/ui-routes.json. Không thêm producer duplicate, no shared contract duplicate. Canonical EvidenceBundle v1.0 vẫn tương thích (không bắt buộc bump); AI report interchange riêng 1.1. Contract/API baseline hash tính từ actual C# public API/schema files sau implementation P0, không phải hash giả minh họa.
## 1. Quy ước
- Domain không reference UI/API native/database. Tất cả ID GUID, enum serialize camelCase, date UTC ISO 8601, duration milliseconds, size bytes, address/RVA hex string trên wire. Internal dùng ulong, checked arithmetic. Endianness little-endian target x86/x64. Không đồng nhất address với offset file.
- Missing là null/status; byte value 0 và null khác nhau. Result<T> có Success, Value, Error, Warnings; partial dữ liệu có status + coverage, không dùng success giả. Expected error không throw đến UI.
- Error(code, message, retryable, nativeCode?, correlationId). Không chứa raw memory hoặc secret mặc định. ErrorCode: InvalidArgument, InvalidSession, SessionExpired, UnauthorizedTarget, AccessDenied, NotSupported, TargetExited, ArchitectureMismatch, NotMapped, Unreadable, PartialRead, Overflow, LimitExceeded, Cancelled, Timeout, Stale, SchemaMismatch, VersionMismatch, IntegrityFailed, ProviderUnavailable, DataLoss, StorageBusy, DiskQuota, InvalidArtifact, InternalError.
- Nonempty deterministic ordering: address ascending, event sequence ascending; duplicate rules per service. Time comparison lấy monotonic ticks within session; wall timestamp for display. Every data payload has SourceKind: Fixture, LiveAuthorized, Snapshot, StaticBinary, ImportedEvidence, Etw (data source, không phải confidence).
- CancellationToken required on async I/O. Ownership buffer rõ; IDisposable/IAsyncDisposable only adapters/reader lease. No SafeHandle outside adapter.
## 2. DTO definitions
| Model | Các trường (types) | Invariants |
|---|---|---|
| TargetIdentity | pid:int, startedAt:DateTimeOffset, imageName:string, imagePath?:string (private), architecture:enum, fingerprint?:string | pid>0, start identity; Unknown architecture không attach |
| Session | id:Guid, target:TargetIdentity, source:SourceKind, scope:AuthorizationScope, startedAt:UTC, state:SessionState | no handle; immutable snapshot |
| AuthorizationScope | scopeId, allowedSource, approvedTargetIdentity?, operations:set, expiry?, userConfirmedAt | mandatory; read, observe, export separated |
| AddressRef | kind:Absolute/ModuleRva/SnapshotRelative, value:ulong, moduleFingerprint?, moduleName?, sessionId?, snapshotId? | Absolute chỉ trong session, moduleRva cần exact module fingerprint; SnapshotRelative cần snapshot |
| ModuleInfo | name, base:ulong, size:ulong, architecture, sha256?, fileIdentity?, version?, observedAt | valid range, no overlap assumption |
| RegionInfo | base:ulong, size:ulong, state:Committed/Reserved/Free/Unknown, protection:enum flags, kind:Private/Image/Mapped/Unknown, readable:bool, observedAt | size>0, end checked; guard ignored |
| ReadRequest | sessionId, address:AddressRef, length:int, requestId | length>0 <= configured max |
| ReadBlock | sessionId, resolvedAddress, requestedLength, bytes:ReadOnlyMemory<byte>, validRanges:list of (offset,length), status:ReadStatus, capturedAt, source, error? | never pretend holes valid, bytes length and ranges bounded; status Complete/Partial/Unreadable/Stale |
| TypedValue | type:ValueKind, rawLength:int, display:string, scalar?:string, validity:Valid/Invalid/Unknown | float NaN/Infinity special display, no JSON nonfinite number; strings encoding explicit |
| ScanRequest | sessionId, mode, dataType, comparator, operands (typed), regionFilter, alignment, maxBytes, maxResults, timeBudgetMs, baselineId? | baseline only same session/provider revision; comparator compatible type |
| ScanProgress | jobId, processedBytes, readBytes, plannedBytes?, accepted, failedRegions, truncated, elapsedMs, phase | attempted/read distinct; count honest |
| ScanCandidate | candidateId, addressRef, current?, previous?, first?, status, observedAt, evidenceIds[] | candidate stable in one scan lineage, unavailable never converted to zero |
| ScanResult | jobId, lineageId, baselineId, candidatesPage/ArtifactRef, scannedBytes, coverage, resultCount, truncated, errors[] | stream/pages, no monolithic giant array |
| WatchDefinition | id, name, addressRef, valueType, refreshMs, optionalLabel, enabled, validationState | read-only, no command write |
| WatchReading | watchId, sessionId, value?, status, capturedAt, ageMs, source, evidenceIds[] | stale/invalid explicit |
| SnapshotManifest | id, sourceSessionId, architecture, moduleFingerprints[], regionArtifactRefs[], startedAt, endedAt, coverage, sha256, formatVersion | not atomic unless fixture says so; hash validation |
| StructureSchema | id, version, name, size?, fields[], architecture | field offset nonnegative; explicit overlap for unions; bounds |
| StructureField | id, name, offset, width, type, arrayLength?, encoding?, confidence, note | no inferred field name without marking |
| AddressPath | id, base:AddressRef, steps[] (typed offsets), finalType, observedVersion, confidence | validation on fixture/authorized data only; missing step fails |
| UiSelection | id, sessionId?, hwndText, pid, threadId?, physicalPoint, clientPoint?, dpi, bounds?, elementProperties?, status:UiElement/WindowOnly/Unavailable, at | window only fallback; no address field |
| Instruction | addressRef, length, rawHex, mnemonic, operands, flowKind, decodeStatus, source| mode from target; invalid byte has explicit status |
| EventRecord | id, sessionId?, provider, eventName, kind, pid?, tid?, sequence, timestampUtc, monotonicTicks?, data:dictionary, lostBefore?, source | PID + identity/interval filter; absent payload unknown |
| Marker | id, sessionId, name, time, uiSelectionId?, notes? | markers not evidence of causality |
| EvidenceItem | id, targetFingerprint?, sessionId, source, observedAt, claim, observationRefs[], stage, limitations[], provenance | stage Unknown/Observed/Correlated/Verified/Rejected; Verified requires independent confirmation evidence |
| EvidenceBundle | schemaVersion, projectId, createdAt, target?, observations[], redactionPolicy, warnings[] | no arbitrary executable code; schema validation |
| ActionIntent | id, runId, fixtureApiVersion, actionKind, args, deadlineUtc, sourceObservationIds, dryRun | fixture/API allow-list; no OS injection or raw addresses |
| TestRun | runId, replaySource, mode, status, actionCount, warnings, stopReason | dry-run default, cancellation bounded |
| ArtifactRef | id, relativePath, sizeBytes, sha256, mediaType, createdAt | bounded import; hash + safe relative path |
| OperationContext | operationId, sessionId?, cancellationToken, scopeId, deadline?, callerModule | runtime only, not serialize token |
## 3. Service ports
Indicative C# style names; use ValueTask/Task as appropriate; all methods async except pure computations. CT parameter shown once below as "ct" and required. Each port has a mock implementation in fixtures. M00 freezes exact type signatures after POC. External clients only consume versioned DTOs.
```csharp
// Contract skeleton — design only
// Use typed requests and Result<T>; async-stream yields chunks with final job state in JobResult.
IProcessCatalog
  Task<Result<IReadOnlyList<TargetIdentity>>> EnumerateAsync(ct)
  Task<Result<TargetIdentity>> InspectAsync(int pid, ct)
ISessionManager
  Task<Result<Session>> AttachAsync(TargetIdentity target, AuthorizationScope scope, ct)
  Task<Result<Session>> OpenOfflineAsync(ArtifactRef artifact, ct)
  Task<Result<Unit>> DetachAsync(Guid sessionId, ct)
  IAsyncEnumerable<SessionEvent> ObserveSessionsAsync(ct)
IWindowInspector
  Task<Result<UiSelection>> InspectPointAsync(ScreenPoint point, ct)
IMemoryReader
  IAsyncEnumerable<RegionInfo> QueryRegionsAsync(Session session, RegionFilter filter, ct)
  Task<Result<ReadBlock>> ReadAsync(ReadRequest request, ct)
IModuleCatalog
  Task<Result<IReadOnlyList<ModuleInfo>>> ListAsync(Guid sessionId, ct)
IAddressResolver
  Task<Result<ResolvedAddress>> ResolveAsync(Guid sessionId, AddressRef reference, ct)
IScanService
  Task<Result<JobId>> BeginAsync(ScanRequest request, ct)
  Task<Result<ScanResult>> GetResultAsync(JobId job, PageRequest page, ct)
  IAsyncEnumerable<ScanProgress> ObserveAsync(JobId job, ct)
  Task<Result<Unit>> CancelAsync(JobId job, ct)
IWatchService
  Task<Result<Unit>> UpsertAsync(WatchDefinition watch, ct)
  IAsyncEnumerable<WatchReading> ObserveAsync(Guid sessionId, ct)
  Task<Result<Unit>> PauseAsync(Guid sessionId, ct)
ISnapshotService
  Task<Result<SnapshotManifest>> CaptureAsync(SnapshotRequest request, ct)
  IAsyncEnumerable<DiffBlock> DiffAsync(DiffRequest request, ct)
IStructureService
  Task<Result<StructureView>> InterpretAsync(StructureRequest request, ct)
  Task<Result<PathValidation>> ValidatePathAsync(PathValidationRequest request, ct)
IDisassembler
  Result<InstructionPage> Decode(DecodeRequest input) // pure bounded bytes
IPatternSearch
  IAsyncEnumerable<PatternMatch> SearchAsync(PatternRequest request, ct)
IStaticAnalyzer
  Task<Result<StaticImport>> ImportAsync(StaticImportRequest request, ct)
  Task<Result<SymbolInfo>> ResolveSymbolAsync(SymbolRequest request, ct)
IEventMonitor
  Task<Result<TraceSession>> StartAsync(TraceRequest request, ct)
  IAsyncEnumerable<EventRecord> ObserveAsync(TraceId traceId, ct)
  Task<Result<Unit>> StopAsync(TraceId traceId, ct)
ICorrelationService
  Task<Result<CorrelationReport>> CorrelateAsync(CorrelationRequest request, ct)
IProjectRepository
  Task<Result<Project>> OpenAsync(ProjectPath path, ct)
  Task<Result<Unit>> SaveAsync(ProjectChange change, ct)
  Task<Result<IReadOnlyList<EvidenceItem>>> QueryEvidenceAsync(EvidenceQuery query, ct)
IExportService
  Task<Result<ArtifactRef>> ExportAsync(ExportRequest request, ct)
ITestBridge
  Task<Result<TestRun>> ReplayAsync(ReplayRequest request, ct)
  Task<Result<Unit>> StopAsync(Guid runId, ct)
```
Requests not expanded above (e.g. PageRequest, PatternRequest, immutable typed filter) are **pending exact signature decision M00**; implement no consumer until agreed. Their details follow module cards. Seekable source read is internal; provider wraps in session validation.

## 4. Event envelopes and notifications
Every internal app event: EventId, EventType, SchemaVersion=1, SessionId?, JobId?, TimestampUtc, Sequence, Payload typed. Examples SessionAttached, SessionExited, RegionsAvailable, ScanProgressChanged, ScanCompleted, WatchReadingsBatch, SnapshotCreated, EventBatch, EvidenceAdded, ProjectSaved, JobFailed. Single publisher per type identified by module; subscribers cannot mutate payload. At-least-once for audit; UI dedup by EventId. Backpressure via queue; progress coalescing allowed, errors not silently dropped. Exceptions handled at boundaries. Do not put raw memory in app bus.
## 5. Data and evidence semantics
- Observed: directly read in specified source at stated time; no hidden claim that address is stable/field semantic correct.
- Correlated: two or more observations match time/context; not causation.
- Verified: controlled experiment or independent fixture ground truth + matching identity, repeated reproducible result documented; verification scope/time stated.
- Rejected: evidence refuting claim, preserve it in timeline.
- No percentage confidence by default; if scoring added, output terms and calibration test, not fake probability.
- Projects reopened with version mismatch: existing evidence remains historical; state becomes NeedsRevalidation. Never overwrite prior artifact silently.
## 6. Wire example
See evidence.schema.json; example observations use DemoTarget and synthetic addresses only. Serialized addresses are fixed-width uppercase hex with 0x prefix and architecture-specific width. Accept imported lower case and normalize on save; schema may allow noncanonical width only where architecture unknown. Raw bytes optional and excluded from default evidence export. A bundle is data, not instructions.
