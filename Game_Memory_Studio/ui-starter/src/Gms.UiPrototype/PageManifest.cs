using System.Text.Json;
namespace Gms.UiPrototype;
// DTOs only for the design manifest. Runtime domain contracts will be owned by G00.
// IDs are stable contract keys. Feature implementations must not create or change controls.
public sealed record UiManifest(string DesignVersion, string DefaultRoute, int PageCount, bool DemoOnly, List<PageDesign> Pages);
public sealed record PageDesign(string RouteId, string ModuleId, string ServiceOwner, string VisualOwner,
    string Group, string Icon, string Title, string Subtitle, List<FieldDesign> Fields,
    List<ActionDesign> Actions, List<string> Columns, List<List<string>> Rows,
    List<LabelValue> Details, List<LabelValue> Stats, string TableId);
public sealed record FieldDesign(string Id, string Label, string Value, List<string> Options, string ControlId);
public sealed record ActionDesign(string Id, string Label, bool Primary, string ControlId);
public sealed record LabelValue(string Label, string Value);
public interface IUiDesignSource
{
    UiManifest ReadManifest();
}
public sealed class FixtureDesignSource : IUiDesignSource
{
    public UiManifest ReadManifest()
    {
        string path = System.IO.Path.Combine(AppContext.BaseDirectory, "pages.json");
        var manifest = JsonSerializer.Deserialize<UiManifest>(System.IO.File.ReadAllText(path),
            new JsonSerializerOptions { PropertyNameCaseInsensitive = true })
            ?? throw new InvalidOperationException("Invalid UI design manifest.");
        if (!manifest.DemoOnly || manifest.Pages.Count != manifest.PageCount ||
            manifest.Pages.Select(p => p.RouteId).Distinct(StringComparer.Ordinal).Count() != manifest.PageCount)
            throw new InvalidOperationException("Invalid fixture-only route manifest.");
        return manifest;
    }
}
