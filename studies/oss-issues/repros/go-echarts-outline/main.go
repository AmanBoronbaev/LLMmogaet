package main
import("os";"github.com/go-echarts/go-echarts/v2/charts";"github.com/go-echarts/go-echarts/v2/opts")
func main(){l:=charts.NewLiquid();l.SetGlobalOptions(charts.WithInitializationOpts(opts.Initialization{ChartID:"outlineDemo",Renderer:"svg",Width:"320px",Height:"240px"})); c:=opts.LiquidChart{IsWaveAnimation:opts.Bool(false)};if len(os.Args)>1{c.IsShowOutline=opts.Bool(os.Args[1]=="true")}; l.AddSeries("fill",[]opts.LiquidData{{Value:.6}},charts.WithLiquidChartOpts(c));if err:=l.Render(os.Stdout);err!=nil{panic(err)}}
