// Command higgs4l tests the hypothesis of the background only on the four-lepton events of the CMS open data, for
// F6 Chapter 7. It scans a window of 9 GeV across the masses, draws toys of the count in the window from 121 to
// 130 GeV, checks how the p-values of toys spread, and writes the power of the count test. See README.md.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
)

// Summary is the content of summary.json.
type Summary struct {
	Seed     uint64             `json:"seed"`
	Window   map[string]float64 `json:"window"`
	Scan     map[string]float64 `json:"scan"`
	Toys     map[string]float64 `json:"toys"`
	Critical map[string]float64 `json:"critical"`
}

type table struct {
	b strings.Builder
}

func (t *table) row(format string, a ...any) { fmt.Fprintf(&t.b, format+"\n", a...) }

func write(dir, name, head string, t *table) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(head+t.b.String()), 0o644)
}

func round(v float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(v*p) / p
}

// sig rounds v to d significant figures.
func sig(v float64, d int) float64 {
	if v == 0 {
		return 0
	}
	return round(v, d-1-int(math.Floor(math.Log10(math.Abs(v)))))
}

func run(args []string, stderr io.Writer) error {
	fs := flag.NewFlagSet("higgs4l", flag.ContinueOnError)
	fs.SetOutput(stderr)
	out := fs.String("out", "F6/higgs4l/out", "the output folder")
	data := fs.String("data", "../data/F6/cms-higgs4l/extract/events.csv", "the events of cms-higgs4l")
	toys := fs.Int("toys", 1000000, "the toys of the count in the window")
	seed := fs.Uint64("seed", 2026, "the first word of every seed")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *toys < 10000 {
		return fmt.Errorf("higgs4l: need at least 10000 toys")
	}
	ev, err := Read(*data)
	if err != nil {
		return err
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	rng := func(k uint64) *rand.Rand { return rand.New(rand.NewPCG(*seed, k)) }
	head := fmt.Sprintf("# higgs4l -toys %d -seed %d\n", *toys, *seed)
	const n, b, s = 12, 4.2, 8.0
	sum := Summary{Seed: *seed}

	// The window from 121 to 130 GeV, and the scan of the window from 105 to 160 GeV.
	p := PValue(n, b)
	sum.Window = map[string]float64{"events": float64(Count(ev, 121, 130)), "sidebands": float64(Count(ev, 103, 118) + Count(ev, 133, 148)),
		"b": b, "p": sig(p, 5), "z": round(Z(p), 4), "z_gauss": round((n-b)/math.Sqrt(b), 3)}
	var t table
	t.row("m,n,nsb,b,p,z")
	low := Point{P: 2}
	for _, q := range Scan(ev, 105, 160, 0.5) {
		t.row("%.1f,%d,%d,%.2f,%.5g,%.3f", q.M, q.N, q.Nsb, q.B, q.P, Z(q.P))
		if q.P < low.P {
			low = q
		}
	}
	if err := write(*out, "scan.csv", head, &t); err != nil {
		return err
	}
	sum.Scan = map[string]float64{"m": low.M, "n": float64(low.N), "b": low.B, "p": sig(low.P, 4), "z": round(Z(low.P), 3)}

	// Toys of the count on the background 4.2: their histogram against the Poisson distribution.
	r := rng(7)
	hist := make([]int, 31)
	hits := 0
	for range *toys {
		k := Draw(b, r)
		hist[min(k, 30)]++
		if k >= n {
			hits++
		}
	}
	pt := float64(hits) / float64(*toys)
	sum.Toys = map[string]float64{"toys": float64(*toys), "hits": float64(hits), "p": sig(pt, 4),
		"error": sig(math.Sqrt(pt*(1-pt)/float64(*toys)), 2)}
	t = table{}
	t.row("k,toys,expected")
	for k := 0; k <= 20; k++ {
		t.row("%d,%d,%.2f", k, hist[k], float64(*toys)*Poisson(k, b))
	}
	if err := write(*out, "toys.csv", head, &t); err != nil {
		return err
	}

	// The p-values of 200 000 toys under the background only: the fraction with p <= alpha, for a count on 4.2
	// and for a Gaussian measurement.
	const k = 200000
	pc, pg := make([]float64, k), make([]float64, k)
	rc, rg := rng(8), rng(9)
	for i := range k {
		pc[i] = PValue(Draw(b, rc), b)
		pg[i] = P(rg.NormFloat64())
	}
	t = table{}
	t.row("alpha,count,gauss")
	for a := 0; a <= 200; a++ {
		alpha := float64(a) / 200
		fc, fg := 0, 0
		for i := range k {
			if pc[i] <= alpha+1e-12 {
				fc++
			}
			if pg[i] <= alpha {
				fg++
			}
		}
		t.row("%.3f,%.5f,%.5f", alpha, float64(fc)/k, float64(fg)/k)
	}
	if err := write(*out, "p-cdf.csv", head, &t); err != nil {
		return err
	}

	// The critical counts at 0.05, 3 and 5 sigma, and the power against signals from 0 to 25.
	sum.Critical = map[string]float64{}
	t = table{}
	t.row("s,power05,power3,power5")
	c05, c3, c5 := Critical(b, 0.05), Critical(b, P(3)), Critical(b, P(5))
	for _, c := range []struct {
		name string
		c    int
	}{{"0.05", c05}, {"3sigma", c3}, {"5sigma", c5}} {
		sum.Critical["c_"+c.name] = float64(c.c)
		sum.Critical["size_"+c.name] = sig(PValue(c.c, b), 4)
		sum.Critical["power_"+c.name] = round(Power(c.c, b, s), 4)
	}
	for i := 0; i <= 100; i++ {
		x := float64(i) / 4
		t.row("%.2f,%.5f,%.5f,%.5f", x, Power(c05, b, x), Power(c3, b, x), Power(c5, b, x))
	}
	if err := write(*out, "power.csv", head, &t); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(js, '\n'), 0o644)
}

func main() {
	if err := run(os.Args[1:], os.Stderr); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
