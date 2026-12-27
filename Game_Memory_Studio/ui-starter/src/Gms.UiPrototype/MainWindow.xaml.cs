using System.Data;
using System.Windows;
using System.Windows.Automation;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Media;
namespace Gms.UiPrototype;
public partial class MainWindow : Window
{
    private readonly UiManifest _manifest;
    private readonly Dictionary<string, Button> _navigation = new(StringComparer.Ordinal);
    private PageDesign? _page;
    private bool _loading;
    public MainWindow()
    {
        InitializeComponent();
        // Deliberately no live engine, service or network connection in design prototype.
        _manifest = new FixtureDesignSource().ReadManifest();
        BuildNavigation();
        OpenRoute(_manifest.DefaultRoute);
    }
    private Brush Brush(string key) => (Brush)FindResource(key);
    private TextBlock Text(string text, double size = 13, bool muted = false) => new()
    {
        Text = text, FontSize = size, Foreground = Brush(muted ? "Gms.Muted" : "Gms.Ink"),
        TextWrapping = TextWrapping.Wrap, TextTrimming = TextTrimming.None
    };
    private static string NavLabel(PageDesign p) => p.RouteId switch
    {
        "gms.m14.overview" => "Overview", "gms.m14.settings" => "Settings",
        "gms.m07.structure" => "Structures", "gms.m11.correlation" => "Correlation",
        "gms.m16.providers" => "AI Providers", _ => p.Title
    };
    private void BuildNavigation()
    {
        foreach (string group in new[] { "START", "TARGET", "MEMORY", "ANALYSIS", "MONITOR", "PROJECT", "AI STUDIO" })
        {
            var label = Text(group, 10, true); label.FontWeight = FontWeights.Bold;
            label.Margin = new Thickness(10, 13, 0, 5); NavigationPanel.Children.Add(label);
            foreach (var p in _manifest.Pages.Where(p => p.Group == group))
            {
                var content = new StackPanel { Orientation = Orientation.Horizontal };
                var icon = Text(p.Icon, 17); icon.Width = 25; icon.Foreground = Brush("Gms.Accent");
                content.Children.Add(icon); var title = Text(NavLabel(p), 12); title.VerticalAlignment = VerticalAlignment.Center; content.Children.Add(title);
                var b = new Button { Style = (Style)FindResource("Gms.NavButton"), Content = content, Tag = p.RouteId, Margin = new Thickness(0, 1, 0, 0) };
                AutomationProperties.SetAutomationId(b, p.RouteId + ".nav"); b.Click += TopNav_Click;
                _navigation.Add(p.RouteId, b); NavigationPanel.Children.Add(b);
            }
        }
    }
    private void TopNav_Click(object sender, RoutedEventArgs e)
    {
        if (sender is Button { Tag: string id }) OpenRoute(id);
    }
    private void OpenRoute(string route)
    {
        _page = _manifest.Pages.FirstOrDefault(p => p.RouteId == route) ?? _manifest.Pages.First(p => p.RouteId == _manifest.DefaultRoute);
        _loading = true;
        Breadcrumb.Text = _page.Group + " / " + _page.ModuleId; PageTitle.Text = _page.Title; PageSubtitle.Text = _page.Subtitle;
        ModuleBadge.Text = "MODULE " + _page.ModuleId + " · G08 UI"; RouteStatus.Text = _page.RouteId;
        StatusText.Text = "Design preview — no actual process connection";
        foreach (var (id,b) in _navigation) b.Background = id == _page.RouteId ? Brush("Gms.Selected") : Brushes.Transparent;
        Metrics.Children.Clear(); Metrics.Visibility = _page.Stats.Count == 0 ? Visibility.Collapsed : Visibility.Visible;
        foreach (var m in _page.Stats)
        {
            var stack = new StackPanel();
            var cap = Text(m.Label, 10, true); cap.FontWeight = FontWeights.SemiBold; stack.Children.Add(cap);
            var val = Text(m.Value, 22); val.FontWeight = FontWeights.SemiBold; val.Margin = new Thickness(0,5,0,0); stack.Children.Add(val);
            Metrics.Children.Add(new Border { Style = (Style)FindResource("Gms.Card"), Height = 71,
                Margin = new Thickness(0,0,12,0), Padding = new Thickness(15,12,15,12), Child = stack });
        }
        Fields.Children.Clear(); Fields.Visibility = _page.Fields.Count == 0 ? Visibility.Collapsed : Visibility.Visible;
        Fields.Columns = Math.Min(4, Math.Max(1, _page.Fields.Count));
        foreach (var f in _page.Fields)
        {
            var st = new StackPanel { Margin = new Thickness(0,0,12,0) };
            var label = Text(f.Label, 11, true); label.FontWeight = FontWeights.SemiBold; label.Margin = new Thickness(0,0,0,6);
            st.Children.Add(label);
            FrameworkElement c = f.Options.Count > 0
                ? new ComboBox { ItemsSource = f.Options, SelectedItem = f.Value }
                : new TextBox { Text = f.Value };
            AutomationProperties.SetAutomationId(c, f.ControlId); AutomationProperties.SetName(c, f.Label);
            st.Children.Add(c); Fields.Children.Add(st);
        }
        Actions.Children.Clear();
        foreach (var a in _page.Actions)
        {
            var b = new Button { Content = a.Label, Margin = new Thickness(0,0,8,0), Tag = a.ControlId,
                Style = a.Primary ? (Style)FindResource("Gms.PrimaryButton") : (Style)FindResource(typeof(Button)) };
            AutomationProperties.SetAutomationId(b, a.ControlId);
            b.Click += DemoAction_Click; Actions.Children.Add(b);
        }
        AutomationProperties.SetAutomationId(ResultsGrid, _page.TableId);
        FilterInput.Text = "";
        _loading = false; RenderRows(); RenderInspector();
    }
    private void DemoAction_Click(object sender, RoutedEventArgs e)
    {
        if (sender is Button b) StatusText.Text = $"{b.Content}: demo UI event only; connect approved module service in real app.";
    }
    private void FilterInput_TextChanged(object sender, TextChangedEventArgs e)
    {
        if (!_loading && _page != null) RenderRows();
    }
    private void RenderRows()
    {
        if (_page is null) return;
        var p = _page;
        _loading = true;
        ResultsGrid.ItemsSource = null; ResultsGrid.Columns.Clear();
        var t = new DataTable();
        for (int i = 0; i < p.Columns.Count; i++)
        {
            t.Columns.Add("C"+i, typeof(string));
            var col = new DataGridTextColumn { Header = p.Columns[i], Binding = new Binding("C"+i), Width = new DataGridLength(1,DataGridLengthUnitType.Star), MinWidth = 85 };
            var style = new Style(typeof(TextBlock));
            style.Setters.Add(new Setter(TextBlock.TextTrimmingProperty, TextTrimming.CharacterEllipsis));
            if (i == 0) style.Setters.Add(new Setter(TextBlock.FontFamilyProperty, new FontFamily("Consolas")));
            col.ElementStyle = style; ResultsGrid.Columns.Add(col);
        }
        string search = FilterInput.Text.Trim();
        foreach (var r in p.Rows.Where(r => search.Length == 0 || r.Any(v => v.Contains(search, StringComparison.OrdinalIgnoreCase))))
            t.Rows.Add(r.Select(v => (object)v).ToArray());
        ResultsGrid.ItemsSource = t.DefaultView; ResultCount.Text = t.Rows.Count + " rows";
        if (t.Rows.Count > 0) ResultsGrid.SelectedIndex = 0;
        _loading = false; RenderInspector();
    }
    private void ResultsGrid_SelectionChanged(object sender, SelectionChangedEventArgs e)
    {
        if (!_loading) RenderInspector();
    }
    private void RenderInspector()
    {
        if (_page is null) return;
        Inspector.Children.Clear();
        Inspector.Children.Add(Text("Selected row",12,true));
        var row = ResultsGrid.SelectedItem as DataRowView;
        var title = Text(row is null ? _page.Title : row[0]?.ToString() ?? _page.Title, 22);
        title.FontWeight = FontWeights.SemiBold; title.Margin = new Thickness(0,5,0,12); Inspector.Children.Add(title);
        if (row is not null)
            for (int i=1; i<Math.Min(4,_page.Columns.Count); i++) AddDetail(_page.Columns[i],row[i]?.ToString() ?? "—");
        foreach (var d in _page.Details.Take(4)) AddDetail(d.Label,d.Value);
        var note = Text("Design preview. All data is synthetic; no API, target or memory action is executed.",11,true);
        Inspector.Children.Add(new Border { Background = Brush("Gms.Panel2"), BorderBrush = Brush("Gms.Border"),
            BorderThickness = new Thickness(1), CornerRadius = new CornerRadius(6), Padding = new Thickness(10), Margin = new Thickness(0,5,0,0), Child = note });
    }
    private void AddDetail(string label, string val)
    {
        var st = new StackPanel { Margin = new Thickness(0,10,0,10) };
        st.Children.Add(Text(label,11,true)); var v=Text(val,12); v.Margin = new Thickness(0,4,0,0); st.Children.Add(v);
        Inspector.Children.Add(new Border { BorderBrush = Brush("Gms.Border"), BorderThickness = new Thickness(0,1,0,0), Child = st });
    }
}
