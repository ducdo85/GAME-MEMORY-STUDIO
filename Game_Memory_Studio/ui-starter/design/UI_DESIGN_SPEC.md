# GMS — UI Design System & layout freeze v1.2
**Decision:** G08 is the sole visual owner of all 22 screens, including every feature page, shell, XAML/style/theme and control sizes. G00 freezes typed service/interaction contracts and route/control IDs; feature groups implement only business logic, data/services and their own tests. No group other than G08 may modify XAML/style or layout, and G08 cannot alter domain contracts without G00 RFC. This supersedes v1.1 "feature owner writes its UI" rules.
## 1. Deliverable
- src/Gms.UiPrototype: stand-alone Windows WPF .NET 10 x64 **design prototype**, no external packages, no native process or network calls. All route pages consume fixed JSON design manifest. Preview uses synthetic fixture data. Navigation, dropdown/text inputs, table filtering/selection and demo command feedback work locally; button clicks intentionally do not execute product actions.
- preview/Game_Memory_Studio_UI_Preview.html: local browser reference for 22 routes (same manifest and design tokens). No remote assets/network; not shipped as the WPF app. Actual WPF may vary due fonts, rendering; WPF is final visual authority after review on Windows.
- design/pages.json: exact control ids, labels, demo fields, actions, table columns, inspector, route assignments. **Design data, not semantic API**. G00 maps IDs to proper typed requests/ports after contract freeze.
## 2. Visual tokens (WPF device independent pixel, DIP)
| Token | Value |
|---|---|
| Window preview | 1440 × 900 DIP |
| Minimum window | 1100 × 720 DIP |
| Header | 60 DIP |
| Sidebar | 232 DIP; scroll vertically |
| Footer | 32 DIP |
| Content padding | horizontal 24, vertical 20 |
| Between panels | 14 DIP |
| Card padding | 14–16 DIP |
| Card radius | 8 DIP |
| Control radius | 4–6 DIP |
| Main button height | 34 DIP |
| Text input/combobox height | 35 DIP |
| Navigation row | 31 DIP |
| Table row/header | 34/36 DIP |
| Inspector width | default 286 DIP; can resize via splitter |
| Metric card | 71 DIP high |
| Body font | Segoe UI 13 DIP |
| Page title | Segoe UI 25 DIP, semibold |
| Brand/title | 15 DIP semibold |
| Caption / label | 10–12 DIP |
| Address / hex | Consolas 12–13 DIP |
| Background | #101722 |
| Sidebar/header/footer | #141E2C |
| Panel | #1A2636 |
| Input | #14202D |
| Secondary panel | #1E2D3E |
| Border | #2B3B4D |
| Main text | #E8EEF6 |
| Muted text | #9AAFC4 |
| Primary/accent | #48C9E2 |
| Selected row | #234758 |
| Warning | #EBC080 |
| Success | #A3D7AB |

Do not hardcode new colors/fonts/sizes per engine. Use centralized G08 Theme.xaml resources. All page titles have same baseline, same padding. Responsive desktop minimum, use scroll, column resize, virtualized tables; never clip required labels. MainWindow client area and native window chrome differ from HTML viewport. On smaller widths do not shrink font; scroll/adjust inspector. At 125%/150%/200% Windows DPI preserve logical DIPs. Verify on Windows after implementation. Route grouping START, TARGET, MEMORY, ANALYSIS, MONITOR, PROJECT, AI STUDIO. No other menu IDs added outside G00/G08 review.
## 3. Layout geometry (1440×900 logical reference)
- Header spans entire window: left brand ≈232 width, shared commands (Project / Pick window / Select target), context, demo/session status.
- Navigation 232 left, group labels and selectable route rows. Side scroll if necessary. G08 only.
- Main content: title, subtitle, module badge; optional 3 equal summary cards; filter/action card; results grid and detail inspector separated by gutter/splitter. Table scroll internal; outer scroll if smaller display. Main results flexible; inspector default 286 width. No engine can set layout sizes or colors.
- Footer always visible (32), session/source, operation status, current route. Actual product capability badges reflect service status, not mocked output.
- Prototype default route gms.m04.scanner. All 22 route IDs fixed and map to G00 route registry. Every control has stable semantic AutomationId routeId.fieldId/actionId, table id routeId.table. Local data not live. 
## 4. Binding contract (UI freeze)
- G08 owns XAML and page VM or presenter adapters. Feature group owns its module port implementation and feature DTO behavior, not XAML, views, visual state, themes or resource keys. 
- G00 owns actual runtime DTOs and interfaces, including INavigationService, ISessionManager, IJobService and typed port list documented in main contracts. G08's adapters call those ports. Prototype IUiDesignSource reads test-only descriptor; do not let domain/service output alter labels/layout/control IDs. 
- When real module available, G08 replaces mock **data adapter**, not page geometry. Service owner supplies sample result DTOs + test cases and validates behavior. Use async binding, cancellation, statuses, UI dispatcher, virtualized paging. Decisions for adding controls/columns/new route require G08 UX + G00 contract RFC approval and owner review; no self-introduced XAML.
- Real UI capability gating: NotConnected, Offline, Loading, Ready, Empty, Error, Partial, Stale, Cancelled, NotSupported, AwaitingConsent if applicable. Button enabled only with valid inputs & authorization. Display missing as —, unreadable as ??, not zero. Jobs only update UI via shared scheduler. Demo labels must disappear only when verified real provider selected; never present mock as live.
- Command IDs stable: design pages.json lists fields and actions; engine never binds directly to UI control. G08 maps command to typed port (see UI_BINDING_MATRIX); exact request signatures finalized by G00, not guessed from control label. No sensitive key/raw identity in UI logs.
## 5. Acceptance
- Visual baseline review on Windows with 1440×900, 1100×720, 125%, 150%, 200% DPI. Every route loads, no overlaps/clipping, keyboard focus, data table virtualized, confirm status/footer.
- Validate pages route IDs and control IDs unique, every route appears in manifest, G08 visualOwner, service owner unchanged. Theme mandatory. Code review rejects visual modifications by G01–G07/G10. 
- HTML preview rendered from same pages manifest; static/JS validation not a Windows runtime guarantee. Prototype is not production backend, no live data. Build on Windows using dotnet build/run after .NET 10 SDK installed; not built here.

## V1.3 Quick Inspect overlay and verification
See docs/13_QUICK_INSPECT_EVIDENCE.md (relative to DevKit root), and separate QuickInspect preview. Compact 320×160 DIP, expanded 420×300, offset 16, G08 owns all. One observation ID/revision synchronized. Existing Scanner adds optional verification mode; columns trial T1/T2/T3, control, match/coverage/stage (no new route). Actual WPF screen/hotkeys/overlay to implement after approval; UI preview only.
