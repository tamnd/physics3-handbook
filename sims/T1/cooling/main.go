// Command cooling fits Newton's law of cooling, and a law with evaporation, to the log of a cup and writes the data
// for T1, Chapter 5:
//
//	go run ./T1/cooling -out T1/cooling/out
//
// It writes curves.csv (the readings and the fits), loss.csv (the parts of the heat loss of the open mug) and
// summary.json (the parameters with their uncertainties).
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/T1/cooling/model"
)

// Result is what the fits say about one column of the log.
type Result struct {
	Name     string  `json:"name"`
	T0       float64 `json:"t0_C"`
	Tau      float64 `json:"tau_min"` // Newton's law
	TauU     float64 `json:"tau_u_min"`
	S        float64 `json:"s_K"`
	HA       float64 `json:"ha_W_K"` // C over tau
	OpenHA   float64 `json:"open_ha_W_K"`
	OpenHAU  float64 `json:"open_ha_u_W_K"`
	OpenEv   float64 `json:"open_ev_W_Pa"`
	OpenEvU  float64 `json:"open_ev_u_W_Pa"`
	OpenS    float64 `json:"open_s_K"`
	newton   []float64
	open     []float64
	openRest model.Cup
}

// Summary is the content of summary.json.
type Summary struct {
	Ta       float64  `json:"ta_C"`
	C        float64  `json:"c_J_K"`
	RH       float64  `json:"rh"`
	Fits     []Result `json:"fits"`
	Runs     int      `json:"runs"`
	Coverage float64  `json:"coverage_2u"` // the part of the synthetic runs with tau within two uncertainties
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "cooling:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, makes the fits, prints them to w and writes the files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("cooling", flag.ContinueOnError)
	log := fs.String("log", "T1/cooling/lab.csv", "the log: t_min and a column of temperatures (C) for each cup")
	ta := fs.Float64("ta", 21, "the temperature of the room (C)")
	c := fs.Float64("c", 1271.5, "the heat capacity of a cup with its water (J/K)")
	rh := fs.Float64("rh", 0.5, "the relative humidity of the room, from 0 to 1")
	runs := fs.Int("runs", 1000, "the synthetic runs for the test of the uncertainty")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the fits")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(*c > 0 && *rh >= 0 && *rh <= 1) || *runs < 1 {
		return errors.New("need c > 0, rh from 0 to 1 and runs >= 1")
	}
	names, cols, err := read(*log)
	if err != nil {
		return err
	}
	t := cols[0]
	sec := make([]float64, len(t))
	for i := range t {
		sec[i] = 60 * t[i]
	}
	if len(sec) < 5 {
		return errors.New("the log needs at least 5 rows")
	}
	dt := sec[1] - sec[0]
	for i := range sec {
		if !(dt > 0) || math.Abs(sec[i]-float64(i)*dt) > 1e-6*dt {
			return errors.New("the times of the log must start at 0 and grow by equal steps")
		}
	}
	sum := Summary{Ta: *ta, C: *c, RH: *rh, Runs: *runs}
	for k, name := range names[1:] {
		y := cols[k+1]
		f, err := model.FitNewton(sec, y, *ta)
		if err != nil {
			return fmt.Errorf("%s: %w", name, err)
		}
		cup := model.Cup{C: *c, HA: *c / f.P[1], Ta: *ta, RH: *rh, Ev: 1e-5}
		g, err := model.FitOpen(y, dt, cup, true)
		if err != nil {
			return fmt.Errorf("%s with evaporation: %w", name, err)
		}
		cup.HA, cup.Ev = g.P[1], g.P[2]
		r := Result{Name: name, T0: f.P[0], Tau: f.P[1] / 60, TauU: f.U[1] / 60, S: f.S, HA: *c / f.P[1],
			OpenHA: g.P[1], OpenHAU: g.U[1], OpenEv: g.P[2], OpenEvU: g.U[2], OpenS: g.S,
			open: cup.Curve(g.P[0], dt, len(y)-1, 4), openRest: cup}
		for _, x := range sec {
			r.newton = append(r.newton, model.Newton(*ta, f.P[0], f.P[1], x))
		}
		sum.Fits = append(sum.Fits, r)
		fmt.Fprintf(w, "%s: Newton's law tau = %.2f +- %.2f min, s = %.3f K; with evaporation hA = %.4f +- %.4f W/K, %.3g +- %.2g W/Pa, s = %.3f K\n",
			name, r.Tau, r.TauU, r.S, r.OpenHA, r.OpenHAU, r.OpenEv, r.OpenEvU, r.OpenS)
	}
	first := sum.Fits[0]
	sum.Coverage, err = model.Coverage(5, *ta, first.T0, 60*first.Tau, dt, first.S, len(sec)-1, *runs, 2)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "%d synthetic runs: tau within two uncertainties of the true one in %.1f percent\n", *runs, 100*sum.Coverage)
	if *out == "" {
		return nil
	}

	head := fmt.Sprintf("# cooling -log %s -ta %g -c %g -rh %g -runs %d\n", *log, *ta, *c, *rh, *runs)
	var b strings.Builder
	b.WriteString(head + "t_min")
	for _, r := range sum.Fits {
		fmt.Fprintf(&b, ",%s,%s_newton,%s_evap", r.Name, r.Name, r.Name)
	}
	b.WriteString("\n")
	for i := range t {
		fmt.Fprintf(&b, "%g", t[i])
		for k, r := range sum.Fits {
			fmt.Fprintf(&b, ",%.4f,%.4f,%.4f", cols[k+1][i], r.newton[i], r.open[i])
		}
		b.WriteString("\n")
	}
	if err := write(*out, "curves.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	last := sum.Fits[len(sum.Fits)-1]
	b.WriteString(head + "T_C,air_W,evap_W,evap_share\n")
	for x := math.Ceil(*ta) + 4; x <= last.open[0]; x += 2 {
		a, _, e := last.openRest.Loss(x)
		fmt.Fprintf(&b, "%g,%.4f,%.4f,%.4f\n", x, a, e, e/(a+e))
	}
	if err := write(*out, "loss.csv", b.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return write(*out, "summary.json", string(js)+"\n")
}

// read reads a table with a header, past the lines that start with #.
func read(path string) (names []string, cols [][]float64, err error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, nil, err
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.Comment = '#'
	rows, err := r.ReadAll()
	if err != nil {
		return nil, nil, err
	}
	if len(rows) < 2 || len(rows[0]) < 2 || rows[0][0] != "t_min" {
		return nil, nil, fmt.Errorf("%s: need a header t_min,<name>,... and rows of numbers", path)
	}
	names, cols = rows[0], make([][]float64, len(rows[0]))
	for _, row := range rows[1:] {
		for k, s := range row {
			v, err := strconv.ParseFloat(strings.TrimSpace(s), 64)
			if err != nil {
				return nil, nil, fmt.Errorf("%s: %w", path, err)
			}
			cols[k] = append(cols[k], v)
		}
	}
	return names, cols, nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
