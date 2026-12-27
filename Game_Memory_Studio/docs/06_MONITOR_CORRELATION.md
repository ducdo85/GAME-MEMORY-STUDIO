# 07 — Module cards M10–M12
## M10 — Event Monitor (ETW)
**Depends:** M00/M01; M12 persistence interface. **Port:** IEventMonitor. **Dependency:** TraceEvent.
### F100.1 Provider configuration
Config screen: provider category, available/unavailable, scope PID/session, expected data coverage, duration cap, optional ETL path quota. Start requires scope approval and provider support; no privilege escalation. Default fixture EventSource or explicitly selected process lifecycle events; actual OS provider availability differs by Windows build, rights, keywords and session settings. POC must verify each category. No automatic capture system-wide or payload.
| Category | Data when supported | Behavior if unavailable |
|---|---|---|
| Process lifecycle | start/end, PID/identity metadata | mark provider unavailable |
| Thread lifecycle | thread IDs, event times | show missing if not provided |
| Image load | module load/unload and path redacted | not infer from unknown provider |
| File I/O | operation category, path if allowed, result if available | filter scope; only metadata; not guaranteed full |
| Registry | category/key path if allowed/result if present | redact sensitive keys; no registry value contents |
| Network | connection metadata, endpoints redacted, no payload | optional; no packet capture/injection |
| Fixture telemetry | own typed EventSource events, state change and markers | deterministic reference for test |
### F100.2 Timeline
Start/stop/pause view (pause UI ≠ stop capture), live event grid: time, source, PID/TID, category, operation, status/result, details expanded. Sequence ordering, filter operation/path substring/status/time; filter non-destructive within retained captured scope. Clear view doesn't erase retained trace; Delete trace requires confirm. Lost events shown gap marker and count; buffer cap not silently drop. Show Capture state + events/sec, queued, dropped, bytes/time, provider capability.
### F100.3 ETL import/replay
Import authorized ETL as data, validate size, source metadata. Replay at chosen speed or step; preserve original time and sequence separate from playback time. Offline timeline supports filtering; no real target attach.
### F100.4 Boundaries
Not a ProcMon clone: ETW provider schemas and stack availability vary; exact per-file, registry, thread stack details not guaranteed. No custom kernel driver; no reading secrets/payload. Capture scope filter as early as provider allows; discard unrelated events before persistence. Verify process identity/time not just PID.
### Tests
T100 fixture provider, capture/stop/replay; T101 filter by scope/session; T102 simulated dropped event/gap; T103 unavailable provider; T104 high event-rate bounded queue and cancel; T105 no sensitive payload persistence; T106 event ordering and PID reuse.

## M11 — Mouse-to-Evidence Correlation
**Depends:** M02/M05/M06/M08/M10/M12. **Port:** ICorrelationService.
### The fundamental limitation
A pixel/mouse point is not a function pointer. Win32/UIA can identify window/control if accessibility provider exists; if UI is custom-rendered, only window/point may be observable. Even a known control can trigger multiple threads, event handlers, rendering, timers and business logic. Therefore correlation = evidence-driven hypothesis, never "click to exact ASM" by default.
### F110.1 Workspace
Three columns: selected UI element or WindowOnly; timeline markers and events; candidate observations/instructions with evidence refs. User manually picks start/end or a bounded time window (proposed default ±500ms around marker, tunable), optionally selects watch/snapshot from same session. Show selected timestamps, provider coverage, gaps, time source. Marker session mismatch blocks merge.
### F110.2 Evidence generation
Build report from same session/time interval events, selected observations, fixture instrumentation and mapped static code references if supplied. Return candidate claims with supporting and contradictory references, limits, stage. Observation-level facts ("value changed between captures") separated from hypotheses ("could be related to control"). Missing data yields insufficient evidence. No automatic memory-code mapping without concrete reference; no invented register/function/addresses.
### F110.3 Validation
Provide repeatable experiment wizard on owned fixture: create baseline → perform user-approved fixture action → capture after → compare with no-action control → repeat with fixture ground truth or instrumentation. Evidence Verified requires independent confirmation and identity; merely many correlations remain Correlated. Record attempts + contradictions. In production target lacking ground truth, leave as hypotheses.
### F110.4 Visual navigation
Click observation → watch/HEX snapshot; click linked instruction → read-only disassembly/static source; click event → timeline. No direct ASM if no code reference. Pin evidence, annotate, export selected context.
### Tests
T110 fixture marker and known event; T111 custom canvas window-only, no invented address; T112 unrelated timer event control; T113 missing/drop/timestamp mismatch; T114 independent confirmation stage rules; T115 repeatability and contradictions; T116 cross-session rejection.

## M12 — Project Storage, Evidence & AI Export
**Depends:** M00. Consumers all. **Ports:** IProjectRepository/IExportService. **Deps:** Microsoft.Data.Sqlite, System.Text.Json, crypto BCL.
### F120.1 Project create/open
New Project: name (Vietnamese supported), folder, description, retention settings. Validate paths and permissions, local project recommended; file lock/busy state. Write manifest+DB transaction, migration version. Open project offline by default. On invalid file/schema/hash, show recovery preview read-only or reject; no silent destructive repair. Save debounced/explicit with dirty indicator and queued writes. Export portable bundle with user-selected artifacts.
### F120.2 Tables proposed
projects(id, schema_version, name, created_utc, updated_utc)
targets(id, architecture, fingerprint, image_name, optional_private_path)
sessions(id, target_id, source_kind, start_utc, end_utc, state)
modules(id, session_id, fingerprint, base_hex, size_bytes, observed_utc)
jobs(id, session_id, type, request_json, status, started_utc, completed_utc, coverage_json)
scan_lineages(id, session_id, baseline_artifact_id, parent_job_id)
candidate_pages(id, job_id, artifact_id, page_index, count)
watches(id, project_id, definition_json, version, updated_utc)
structures(id, project_id, version, schema_json, fingerprint)
snapshots(id, session_id, manifest_json, artifact_id)
events(id, trace_id, session_id, seq, at_utc, category, metadata_json, loss_count)
markers(id, session_id, at_utc, ui_selection_json)
evidence(id, session_id, stage, claim, source, at_utc, details_json)
artifact_refs(id, path, sha256, size_bytes, type, created_utc)
audit(id, at_utc, action, scope_id, status, metadata_json)
Create explicit FK/indexes for session, timestamps, job pages, fingerprints; use parameterized queries; WAL and busy timeout only after POC local semantics; one writer queue; no DB locks held while reading target. Schema V1 only creates tables needed V1; V2 migrations add tables. Retention, deletion preview+confirm, transaction cleanup dangling refs.
### F120.3 Evidence bundle
Formats:
- JSON bundle: contracts/evidence.schema.json, schema version, project/session/target fingerprint, selected observations, claims, limitations, redaction profile.
- JSONL: one versioned evidence per line + manifest/hash, stream for large export.
- CSV: selected typed observations/events, proper quoting, formula injection protection when opened in Excel.
- TXT/MD for Cursor/Binary Ninja/other AI: scope, environment, key findings, address forms, source hashes, excerpts selected, confidence/stage, errors and unanswered questions. No unverified claims as facts.
Export preview size + fields, optional raw bytes disabled by default, no executable included. Redaction hides paths, usernames, credentials, actual process identifiers when unnecessary; address/session details only opt-in when appropriate, preserve stable references internally. No auto upload to AI services; output local. Import schema validate limits, sanitize paths/CSV, untrusted text treated as data not prompt instructions. Add export audit and checksum.
### F120.4 Evidence example UX
Evidence table fields Claim / stage / source / scope / time / verified by / limitations. User pin notes to source observations. Changing label does not change original observation; revisions with audit. Evidence can be Rejected, not delete contradictory evidence automatically.
### Tests
T120 create/open Unicode path; T121 migration transaction rollback; T122 corruption/hash/import bounds; T123 CSV injection and JSON schema; T124 redaction/raw bytes opt-in, no credentials; T125 project reopen no live attach; T126 storage quota and orphan handling; T127 concurrent writer/debounce; T128 export deterministic source refs and no fake confirmation.
