# Binding matrix: service implementation → approved UI
Every page built by G08. G00 freezes requests and public ports. Domain groups implement service(s) and return typed data, **never XAML, layout, colors, control placement or page factory**. G08 adapter binds action/fields to typed calls. On missing service use NotSupported/disabled, not synthetic data in production. Exact field/action IDs and columns in pages.json.
| Route | Service-owned group | Ports (from contracts, planned) | Action mapping |
|---|---|---|---|
| gms.m14.overview | G08+G00 | ISessionManager, IProjectRepository, common job/status | new/open project approved shell command |
| gms.m14.settings | G08+G00 | common settings port | apply/reset validated configs |
| gms.m01.target | G01 | IProcessCatalog, ISessionManager | Refresh=Enumerate; Inspect=Inspect; Attach=explicit authorized session |
| gms.m02.picker | G01 | IWindowInspector, marker service | pick/inspect preview; freeze selection; marker |
| gms.m03.map | G01 | IMemoryReader, IModuleCatalog | query regions, navigate hex, set scan scope |
| gms.m03.hex | G01 | IMemoryReader, IAddressResolver | read bounded ref; copy/bookmark |
| gms.m04.scanner | G02 | IScanService | Begin first/next by typed ScanRequest, new lineage, Cancel job |
| gms.m05.watch | G02 | IWatchService | upsert watch, pause, export |
| gms.m06.snapshot | G03 | ISnapshotService | capture/import/diff, valid scope |
| gms.m07.structure | G03 | IStructureService | edit schema metadata, interpret, compare |
| gms.m07.pointer | G03 | IStructureService (offline discovery port RFC) | bounded offline candidate discovery, validate, pin |
| gms.m08.asm | G04 | IDisassembler | decode scoped bytes, navigate static, navigate AI with evidence ID |
| gms.m09.static | G04 | IStaticAnalyzer | import approved file, symbol resolution, static import |
| gms.m10.events | G05 | IEventMonitor | start/stop authorized trace, pause view, export |
| gms.m11.correlation | G05 | ICorrelationService | correlate approved evidence, compare control, pin |
| gms.m12.projects | G06 | IProjectRepository | new/open/save approved local project |
| gms.m12.evidence | G06 | IProjectRepository, IExportService | preview/redact/export/review |
| gms.m13.qa | G07 | ITestBridge | dry-run fixture, approved test, stop |
| gms.m16.providers | G10 | IAiGateway, IAiCredentialStore, profiles port RFC | configure masked key+profile, approved connection test, rotate |
| gms.m16.workspace | G10 | IAiContextBuilder, IAiGateway | outbound preview, consent+begin, cancel |
| gms.m16.review | G10 | IAiReportRepository, comparison service RFC | compare normalized reports, navigate evidence, export |
| gms.m16.debug | G10 | ICodeReviewRunner | approved assignment/isolated worktree review only, test plan/guard |
The generic mock dataset is not the service output contract. Production screen adapters map explicitly per port, e.g. ScanResult → rows and ScanProgress → job status and metric. UI receives canonical immutable ReadBlock/ScanCandidate/EvidenceItem/AiAnalysisReport, not provider-specific JSON nor arbitrary control widget definitions. 
