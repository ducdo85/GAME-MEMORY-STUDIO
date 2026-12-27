# Game Memory Studio — UI Design Freeze FINAL
## Xem ngay
Open preview/Game_Memory_Studio_UI_Preview.html in Chrome/Edge/Firefox (local, no network). Click navigation, filter rows, choose combo fields and action buttons. All data synthetic; actions are design-only. 
## WPF source on Windows
Install .NET 10 SDK (Windows x64). In PowerShell:
```powershell
cd src\Gms.UiPrototype
dotnet restore
dotnet build -c Release
dotnet run -c Release
```
Alternatively open Gms.UiPrototype.csproj in a compatible Visual Studio. Program includes all 22 route UI designs from pages.json, centralized Theme.xaml, MainWindow.xaml, prototype code, no external package, no game/target or external API calls. This environment has no dotnet SDK/Windows WPF runtime; XAML/XML and manifest were statically checked, **not WPF build-tested**. G08/G09 must test compile/render on Windows before visual freeze acceptance. HTML preview is a corresponding reference, not proof of WPF rendering. 
## Integration
G00 establishes actual Contracts and Bootstrap. G08 migrates prototype into designated production app (Gms.App / Gms.Presentation.Pages / Gms.Presentation.Shared), keeping IDs/theme/layout fixed; implements typed adapters for domain services. Other groups only implement functions/interfaces/DTO semantics in own domain assemblies. G08 alone may edit visual code. No duplicate logic in prototype. Do not accept fixture display as real data.
Read design/UI_DESIGN_SPEC.md and UI_BINDING_MATRIX.md, pages.json. All proposed IDs final after project owner approval and Windows UI testing.

## QuickInspect feature preview
Open preview/Game_Memory_Studio_QuickInspect_v1.3.html. It is a local interactive mock of HUD + synchronized main inspector + 3 trial records and no-action control, exports only visible synthetic JSON. Main WPF manifest adds Quick Inspect/Verification/Capture button placeholders; no OS HUD, hotkey registration, live capture or scanning has been implemented. No actual WPF build tests.
