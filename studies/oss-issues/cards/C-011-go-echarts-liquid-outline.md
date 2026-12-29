# C-011 — go-echarts enabling a liquid chart outline removes it

**Status:** submitted with owner approval. 7,655 stars observed. Linux amd64 Go1.27.5, go-echarts v2.7.3 and actual current HEAD `46e3bd74d1e0adc0e8653770805856b03fb51f1a`. Node24.24, jsdom28 and generated ECharts 4.9.0 page plus its bundled liquidfill plugin. Actual execution of the public Liquid.Render path and SVG display lists; not a native-browser screenshot. [Exact Go source](../repros/go-echarts-outline/main.go), [SVG verification JS](../repros/go-echarts-outline/compare-html.cjs), [exact stdout](../repros/go-echarts-outline/compare-html.stdout.txt).

To reproduce: use the Go example as main.go in a Go module with go-echarts/v2 v2.7.3, run it with no arg and with true/false, save release-default.html, release-on.html, release-off.html. Repeat with current commit above (local checkout replace) for head-default.html and head-on/off.html. Install jsdom@28 and put the official asset files referenced in the generated pages in assets/echarts.js (`echarts.min.js`), assets/echarts4.js (`echarts@4.min.js`), assets/liquid.js (`echarts-liquidfill.min.js`) from https://go-echarts.github.io/go-echarts-assets/assets/. Tested SHA256s respectively 987554a0014ad7be585eccc91c4329d050b40c2c0ebd2e8ec84adca82c0eb843, 97000c70420ce0b6c7d9e450d7c9919f97f034fa8ec046ac96719c08a2bbf324, ba223092fb0e0d082fdcca48c919c816aaf5acbd25c8b51ff930f5ad06dd77e3. Execute `node compare-html.cjs` alongside generated HTML. The six generated HTML files existed locally during execution but are not uploaded to this repo; code and exact captured results are preserved. A second test with a nested {show:true} and no other option change restored the missing contour (1 border/15 paths vs 0 border/14 paths).

[ECharts liquidfill public schema](https://github.com/ecomfe/echarts-liquidfill#outline) specifies outline.show bool. [Go series mapping](https://github.com/go-echarts/go-echarts/blob/46e3bd74d1e0adc0e8653770805856b03fb51f1a/charts/series.go#L472) gives a plain boolean. Searches across all issues and PRs: IsShowOutline, outline+liquid, liquidfill+false; no exactly overlapping report found. #287 concerns omitempty/numerical zero, not outline schema. [Bug form](https://github.com/go-echarts/go-echarts/blob/46e3bd74d1e0adc0e8653770805856b03fb51f1a/.github/ISSUE_TEMPLATE/bug-report.yml), README welcomes bug reports; no AI ban found in checked rules. Owner approval required.

## Original reviewed draft (before publication)

**[Bug] Explicitly enabling a liquid chart's outline removes it**

When LiquidChart.IsShowOutline is set to opts.Bool(true), the generated chart loses its visible border. Omitting the option produces the default visible border. Reproduced with v2.7.3, HEAD 46e3bd74d1e0adc0e8653770805856b03fb51f1a, Linux/Go1.27.5, and the generated ECharts 4.9.0 page.

```go
package main
import("os";"github.com/go-echarts/go-echarts/v2/charts";"github.com/go-echarts/go-echarts/v2/opts")
func main(){l:=charts.NewLiquid();l.SetGlobalOptions(charts.WithInitializationOpts(opts.Initialization{ChartID:"outlineDemo",Renderer:"svg",Width:"320px",Height:"240px"})); c:=opts.LiquidChart{IsWaveAnimation:opts.Bool(false)};if len(os.Args)>1{c.IsShowOutline=opts.Bool(os.Args[1]=="true")}; l.AddSeries("fill",[]opts.LiquidData{{Value:.6}},charts.WithLiquidChartOpts(c));if err:=l.Render(os.Stdout);err!=nil{panic(err)}}
```

Generate HTML files using no argument, true, and false. The actual SVG rendering via jsdom produced:

```
release default 4.9.0 {"show":true,"border8":1,"svgPaths":15}
release on 4.9.0 {"show":null,"border8":0,"svgPaths":14}
release off 4.9.0 {"show":null,"border8":0,"svgPaths":14}
head default 4.9.0 {"show":true,"border8":1,"svgPaths":15}
head on 4.9.0 {"show":null,"border8":0,"svgPaths":14}
head off 4.9.0 {"show":null,"border8":0,"svgPaths":14}
```

Expected: explicit true has the same visible outline as the default; explicit false hides it. Actual: both true and false hide it. The generated option uses `outline:true`, but the documented plugin schema is `outline:{show:true}` ([reference](https://github.com/ecomfe/echarts-liquidfill#outline)). The renderer's lookup of outline.show gives null for the scalar version. Substituting only {show:true} restored the 8-pixel #294D99 border (1 stroke/15 SVG paths). Checked using actual SVG rendering with jsdom and a canvas text-measurement stub, not a native browser screenshot. Suggest adapting the Go mapping to the nested option rather than emitting a plain boolean.

Disclosure: Found, reproduced, checked for duplicates and drafted with OpenAI Astra 6.2 AI assistance, using a standalone example rather than a claimed production incident.


**Owner approval:** On 2026-12-29 UTC the owner approved this exact report for submission, including AI disclosure. Final checks found no exact duplicates; publication is recorded below.


**Verified upstream publication:** [go-echarts/go-echarts #649](https://github.com/go-echarts/go-echarts/issues/649), 2026-12-29T20:47:03Z. Author AmanBoronbaev; issue body discloses Astra 6.2 AI assistance. GitHub API confirmed state open, 0 comments at the registration check. No maintainer confirmation inferred.
