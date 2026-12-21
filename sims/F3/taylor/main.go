// Command taylor computes the partial sums of the Taylor series of F3, Chapter 2 and the period of a pendulum at any
// amplitude, and writes the data:
//
//	go run ./F3/taylor -out F3/taylor/out
//
// It writes sums.csv (the partial sums of the text against the exact functions and the bound of Lagrange), period.csv
// (the ratio T/T0 by the AGM, the midpoint rule, RK4 and the series, from 5 to 175 degrees), swing.csv (the swing at
// 10 and 90 degrees by RK4) and summary.json (the limits of each order, the steps of the AGM and the largest errors).
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/F3/taylor/model"
)

const deg = math.Pi / 180

// A case of sums.csv: a function, its power, the point and the orders.
type sumCase struct {
	f      model.Func
	p, x   float64
	orders []int
}

func upTo(n int) []int {
	o := make([]int, n+1)
	for i := range o {
		o[i] = i
	}
	return o
}

// The partial sums of sec:ser-taylor and sec:ser-error.
var cases = []sumCase{
	{model.Binomial, 0.5, 0.02, upTo(3)},
	{model.Exp, 0, 0.1, upTo(5)},
	{model.Exp, 0, 3, upTo(12)},
	{model.Log, 0, 0.5, upTo(16)},
	{model.Log, 0, 1, append(upTo(20), 100, 1000)},
	{model.Log, 0, 1.5, upTo(20)},
	{model.Sin, 0, 0.1, upTo(7)},
	{model.Sin, 0, 0.5, upTo(7)},
	{model.Cos, 0, 0.5, upTo(6)},
}

// Limit is the amplitude up to which the series of one order is good to 0.1 and to 1 percent.
type Limit struct {
	Order    int     `json:"order"`
	Tenth    float64 `json:"tenth_percent_deg"`
	Percent  float64 `json:"percent_deg"`
	Series   string  `json:"series"`
	Constant float64 `json:"coefficient"`
}

// Summary is the content of summary.json.
type Summary struct {
	Points      int          `json:"midpoint_points"`
	H           float64      `json:"rk4_step"`
	Limits      []Limit      `json:"limits"`
	AGM90       [][2]float64 `json:"agm_steps_90"`
	AGMSteps170 int          `json:"agm_steps_170"` // the steps until a and b agree to the rounding
	SinReach    []float64    `json:"sin_reach"`     // the first x > 0 where |P_n - sin| = 0.01, n = 1, 3, 5, 7
	Clock       float64      `json:"clock_s_per_day"`
	MaxMidpoint float64      `json:"max_midpoint_error"` // the largest relative error of period.csv, 5 to 90 degrees
	MaxRK4      float64      `json:"max_rk4_error"`      // the largest relative error of period.csv, 5 to 175 degrees
	Ln2Terms    []float64    `json:"ln2_10_1000"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "taylor:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, computes, writes the files and prints one line of result to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("taylor", flag.ContinueOnError)
	points := fs.Int("points", 8, "the points of the midpoint rule")
	h := fs.Float64("h", 1e-3, "the step of RK4, in units of T0")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *points < 1 || *points > 1_000_000 || !(*h >= 1e-5 && *h <= 0.01) {
		return fmt.Errorf("need 1 <= points <= 1000000 and 1e-5 <= h <= 0.01")
	}
	head := fmt.Sprintf("# taylor -points %d -h %g\n", *points, *h)

	var b strings.Builder
	b.WriteString(head + "function,p,x,order,sum,exact,error,bound\n")
	for _, c := range cases {
		for _, n := range c.orders {
			s, err := model.Sum(c.f, c.p, n, c.x)
			if err != nil {
				return err
			}
			e, _ := model.Exact(c.f, c.p, c.x)
			bd, _ := model.Bound(c.f, c.p, n, c.x)
			fmt.Fprintf(&b, "%s,%g,%g,%d,%.12g,%.12g,%.6e,%.6e\n", model.Names[c.f], c.p, c.x, n, s, e, s-e, bd)
		}
	}
	if err := write(*out, "sums.csv", b.String()); err != nil {
		return err
	}

	sum := Summary{Points: *points, H: *h}
	b.Reset()
	b.WriteString(head + "deg,exact,midpoint,rk4,kappa3,series0,series1,series2,series3\n")
	for d := 5.0; d <= 175; d += 5 {
		th := d * deg
		ex, _ := model.Ratio(th)
		mid, err := model.Midpoint(th, *points)
		if err != nil {
			return err
		}
		rk, err := model.Turn(th, *h)
		if err != nil {
			return err
		}
		k3, _ := model.KappaSeries(th, 3)
		fmt.Fprintf(&b, "%g,%.12f,%.12f,%.12f,%.12f", d, ex, mid, rk, k3)
		for o := range model.AmplitudeCoefficients {
			s, _ := model.AmplitudeSeries(th, o)
			fmt.Fprintf(&b, ",%.12f", s)
		}
		b.WriteString("\n")
		if d <= 90 {
			sum.MaxMidpoint = math.Max(sum.MaxMidpoint, math.Abs(mid/ex-1))
		}
		sum.MaxRK4 = math.Max(sum.MaxRK4, math.Abs(rk/ex-1))
	}
	if err := write(*out, "period.csv", b.String()); err != nil {
		return err
	}

	b.Reset()
	b.WriteString(head + "t,theta10,theta90\n")
	n := int(math.Round(5 / *h)) // 5 T0, written at 501 times
	s10, err := model.Swing(10*deg, *h, n)
	if err != nil {
		return err
	}
	s90, _ := model.Swing(90*deg, *h, n)
	every := max(1, n/500)
	for i := 0; i <= n; i += every {
		fmt.Fprintf(&b, "%.6f,%.9f,%.9f\n", float64(i)**h, s10[i], s90[i])
	}
	if err := write(*out, "swing.csv", b.String()); err != nil {
		return err
	}

	names := []string{"T = T0", "1 + theta0^2/16", "+ 11 theta0^4/3072", "+ 173 theta0^6/737280"}
	for o, c := range model.AmplitudeCoefficients {
		a, _ := model.Limit(o, 0.001)
		p, _ := model.Limit(o, 0.01)
		sum.Limits = append(sum.Limits, Limit{Order: o, Tenth: a / deg, Percent: p / deg, Series: names[o], Constant: c})
	}
	_, sum.AGM90 = model.AGM(1, math.Cos(45*deg))
	_, s170 := model.AGM(1, math.Cos(85*deg))
	sum.AGMSteps170 = len(s170) - 1
	for _, k := range []int{1, 3, 5, 7} {
		r, _ := model.Reach(model.Sin, 0, k, 0.01, 1e-3, 2*math.Pi)
		sum.SinReach = append(sum.SinReach, r)
	}
	sum.Clock = (math.Pow(4*deg, 2) - math.Pow(3*deg, 2)) / 16 * 86400
	l10, _ := model.Sum(model.Log, 0, 10, 1)
	l1000, _ := model.Sum(model.Log, 0, 1000, 1)
	sum.Ln2Terms = []float64{l10, l1000}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	_, err = fmt.Fprintf(w, "T = T0 good to 1 percent up to %.1f degrees; midpoint rule with %d points to %.1e; RK4 to %.1e\n",
		sum.Limits[0].Percent, *points, sum.MaxMidpoint, sum.MaxRK4)
	return err
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
