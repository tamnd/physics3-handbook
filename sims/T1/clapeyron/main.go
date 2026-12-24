// Command clapeyron integrates the Clausius-Clapeyron equation for water from its boiling point, compares the curves
// with the tables of NIST and writes the data for T1, Chapter 12:
//
//	go run ./T1/clapeyron -out T1/clapeyron/out
//
// It writes curve.csv (the measured vapour pressure and three curves of the equation), boiling.csv (the boiling point
// against the pressure) and summary.json (the largest errors).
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

	"github.com/tamnd/physics3-handbook/sims/T1/clapeyron/model"
)

// Row is one temperature of the table: the measured pressure and those of the three curves, in Pa. Fixed has one
// latent heat, Linear a latent heat that falls along a line, and Table the measured heats and volumes.
type Row struct{ T, P, Fixed, Linear, Table float64 }

// Summary is the content of summary.json. The errors are relative to the measured pressures from 1 to 100 C.
type Summary struct {
	Slope    float64 `json:"slope_J_kg_K"`
	Fixed    float64 `json:"largest_error_fixed"`
	Linear   float64 `json:"largest_error_linear"`
	Table    float64 `json:"largest_error_table"`
	Fixed20  float64 `json:"error_fixed_20C"`
	Linear20 float64 `json:"error_linear_20C"`
	Boil70   float64 `json:"boiling_point_70kPa_C"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "clapeyron:", err)
		os.Exit(1)
	}
}

// curves integrates the equation from the boiling point down to 1 C and up to 150 C at the temperatures of the table.
func curves(t []float64, p []float64, tab model.Table, slope float64) []Row {
	fixed, line := model.Water(0), model.Water(slope)
	var out []Row
	for i, x := range t {
		if x > 423.15 {
			break
		}
		n := int(math.Abs(x-line.T0)) + 1
		out = append(out, Row{x, p[i], fixed.Pressure(x), line.Pressure(x),
			model.Integrate(tab.Rate, line.T0, line.P0, x, 4*n)})
	}
	return out
}

// run parses the flags in args, integrates the curves, prints the errors to w and writes the files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("clapeyron", flag.ContinueOnError)
	data := fs.String("data", "../data/T1/nist-webbook-fluids/extract/water-saturation.csv", "the measured table of water on the line of saturation")
	slope := fs.Float64("slope", -2650, "the slope of the latent heat (J/(kg K)) of the second curve")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the errors")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if !(math.Abs(*slope) < 6000) {
		return errors.New("need a slope of the latent heat below 6000 J/(kg K)")
	}
	t, p, tab, err := read(*data)
	if err != nil {
		return err
	}
	rows := curves(t, p, tab, *slope)
	s := Summary{Slope: *slope}
	line := model.Water(*slope)
	for _, r := range rows {
		if r.T > line.T0+0.1 {
			break
		}
		s.Fixed = math.Max(s.Fixed, math.Abs(r.Fixed/r.P-1))
		s.Linear = math.Max(s.Linear, math.Abs(r.Linear/r.P-1))
		s.Table = math.Max(s.Table, math.Abs(r.Table/r.P-1))
		if math.Abs(r.T-293.15) < 1e-6 {
			s.Fixed20, s.Linear20 = r.Fixed/r.P-1, r.Linear/r.P-1
		}
	}
	b, err := line.Boil(70e3)
	if err != nil {
		return err
	}
	s.Boil70 = b - 273.15
	fmt.Fprintf(w, "largest errors from 1 to 100 C: fixed latent heat %.2f percent, falling latent heat %.2f, measured heats and volumes %.3f\n",
		100*s.Fixed, 100*s.Linear, 100*s.Table)
	fmt.Fprintf(w, "at 20 C: %.2f and %.2f percent; water boils at %.2f C under 70 kPa\n", 100*s.Fixed20, 100*s.Linear20, s.Boil70)
	if *out == "" {
		return nil
	}

	head := fmt.Sprintf("# clapeyron -slope %g\n", *slope)
	var c, d strings.Builder
	c.WriteString(head + "T_K,p_Pa,p_fixed_Pa,p_linear_Pa,p_table_Pa\n")
	for _, r := range rows {
		fmt.Fprintf(&c, "%.2f,%.6g,%.6g,%.6g,%.6g\n", r.T, r.P, r.Fixed, r.Linear, r.Table)
	}
	d.WriteString(head + "p_kPa,t_C\n")
	for q := 20.0; q <= 200; q += 5 {
		b, err := line.Boil(q * 1e3)
		if err != nil {
			return err
		}
		fmt.Fprintf(&d, "%g,%.3f\n", q, b-273.15)
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	for _, f := range [][2]string{{"curve.csv", c.String()}, {"boiling.csv", d.String()}, {"summary.json", string(js) + "\n"}} {
		if err := write(*out, f[0], f[1]); err != nil {
			return err
		}
	}
	return nil
}

// read reads the temperatures (K) and pressures (Pa) of the table, and works out the latent heat (J/kg) and the
// change of the volume (m^3/kg) in each row. It leaves out a last row with no latent heat, the critical point.
func read(path string) (t, p []float64, tab model.Table, err error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, nil, tab, err
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.Comment = '#'
	rows, err := r.ReadAll()
	if err != nil {
		return nil, nil, tab, err
	}
	if len(rows) < 3 || len(rows[0]) < 6 || strings.Join(rows[0][:6], ",") != "T_K,p_MPa,rho_l,rho_v,h_l,h_v" {
		return nil, nil, tab, fmt.Errorf("%s: need the header T_K,p_MPa,rho_l,rho_v,h_l,h_v and rows of numbers", path)
	}
	for _, row := range rows[1:] {
		var x [6]float64
		for i := range x {
			if x[i], err = strconv.ParseFloat(row[i], 64); err != nil {
				return nil, nil, tab, fmt.Errorf("%s: %w", path, err)
			}
		}
		l, dv := 1e3*(x[5]-x[4]), 1/x[3]-1/x[2]
		if !(l > 0 && dv > 0) {
			break
		}
		t, p = append(t, x[0]), append(p, 1e6*x[1])
		tab.T, tab.L, tab.DV = append(tab.T, x[0]), append(tab.L, l), append(tab.DV, dv)
	}
	return t, p, tab, nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
