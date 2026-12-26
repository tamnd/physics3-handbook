// Command vdw works out the isotherms of the van der Waals gas with the Maxwell construction, and writes the data for
// T1, Chapter 13:
//
//	go run ./T1/vdw -out T1/vdw/out
//
// It writes isotherms.csv (the gas at the temperatures of Andrews), coexistence.csv (the reduced pressure and volumes
// of the liquid and the gas) and summary.json (the constants, the critical point and the level lines).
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

	"github.com/tamnd/physics3-handbook/sims/T1/vdw/model"
)

// Level is the level line of one isotherm in summary.json.
type Level struct {
	T    float64 `json:"t_C"`
	P    float64 `json:"p_MPa"`
	VL   float64 `json:"v_liquid_cm3_mol"`
	VG   float64 `json:"v_gas_cm3_mol"`
	Area float64 `json:"area_J_mol"` // of each of the two loops
}

// Summary is the content of summary.json.
type Summary struct {
	Gas    string  `json:"gas"`
	A      float64 `json:"a_Pa_m6_mol2"`
	B      float64 `json:"b_m3_mol"`
	Tc     float64 `json:"tc_K"`
	Pc     float64 `json:"pc_MPa"`
	Vc     float64 `json:"vc_cm3_mol"`          // of the van der Waals gas, 3b
	VcReal float64 `json:"vc_measured_cm3_mol"` // of the real gas
	Levels []Level `json:"levels"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "vdw:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, works out the isotherms, prints the level lines to w and writes the files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("vdw", flag.ContinueOnError)
	data := fs.String("data", "../data/T1/nist-webbook-real-gases/extract/constants.csv", "the table of measured critical points")
	name := fs.String("gas", "CO2", "the formula of the gas in the table")
	temps := fs.String("t", "13.1,21.5,31.1,35.5,48.1", "the temperatures of the isotherms (C), with a comma between them")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the level lines")
	if err := fs.Parse(args); err != nil {
		return err
	}
	tc, pc, rho, err := critical(*data, *name)
	if err != nil {
		return err
	}
	g := model.FromCritical(tc, pc)
	p, v, t := g.FindCritical()
	sum := Summary{Gas: *name, A: g.A, B: g.B, Tc: t, Pc: p / 1e6, Vc: v * 1e6, VcReal: 1e6 / rho}
	fmt.Fprintf(w, "%s: a = %.4f Pa m^6/mol^2, b = %.2f cm^3/mol, critical volume %.1f cm^3/mol (measured %.1f)\n", *name, g.A, g.B*1e6, sum.Vc, sum.VcReal)

	head := fmt.Sprintf("# vdw -gas %s -t %s\n", *name, *temps)
	var iso strings.Builder
	iso.WriteString(head + "t_C,v_cm3_mol,p_MPa,p_level_MPa\n")
	for _, s := range strings.Split(*temps, ",") {
		c, err := strconv.ParseFloat(strings.TrimSpace(s), 64)
		if err != nil {
			return err
		}
		k := c + 273.15
		if !(k > 0) {
			return errors.New("a temperature must be above absolute zero")
		}
		level := model.Pair{}
		if k < tc {
			if level, err = model.Maxwell(k / tc); err != nil {
				return err
			}
			below, _ := level.Areas()
			l := Level{c, level.P * p / 1e6, level.VL * v * 1e6, level.VG * v * 1e6, below * p * v}
			sum.Levels = append(sum.Levels, l)
			fmt.Fprintf(w, "%6.1f C: level line at %.3f MPa from %.1f to %.1f cm^3/mol, loops of %.1f J/mol\n", c, l.P, l.VL, l.VG, l.Area)
		}
		// 200 volumes in equal steps of the logarithm, from 1.3 b to 40 b
		for i := range 200 {
			x := g.B * 1.3 * math.Pow(40/1.3, float64(i)/199)
			q := g.Pressure(x, k)
			f := q
			if x > level.VL*v && x < level.VG*v {
				f = level.P * p
			}
			fmt.Fprintf(&iso, "%g,%.3f,%.5f,%.5f\n", c, x*1e6, q/1e6, f/1e6)
		}
	}
	if *out == "" {
		return nil
	}
	if err := write(*out, "isotherms.csv", iso.String()); err != nil {
		return err
	}
	var co strings.Builder
	co.WriteString(head + "Tr,pr,vr_liquid,vr_gas\n")
	for i := 40; i < 100; i++ {
		q, err := model.Maxwell(float64(i) / 100)
		if err != nil {
			return err
		}
		fmt.Fprintf(&co, "%g,%.7g,%.7g,%.7g\n", q.T, q.P, q.VL, q.VG)
	}
	co.WriteString("1,1,1,1\n")
	if err := write(*out, "coexistence.csv", co.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return write(*out, "summary.json", string(js)+"\n")
}

// critical reads the critical temperature (K), pressure (Pa) and density (mol/m^3) of a gas from the table.
func critical(path, name string) (tc, pc, rho float64, err error) {
	f, err := os.Open(path)
	if err != nil {
		return 0, 0, 0, err
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.Comment = '#'
	rows, err := r.ReadAll()
	if err != nil {
		return 0, 0, 0, err
	}
	for _, row := range rows {
		if row[0] != name || len(row) < 4 {
			continue
		}
		var x [3]float64
		for i := range x {
			if x[i], err = strconv.ParseFloat(row[i+1], 64); err != nil {
				return 0, 0, 0, err
			}
		}
		return x[0], x[1] * 1e6, x[2] * 1e3, nil
	}
	return 0, 0, 0, fmt.Errorf("%s has no row for %s", path, name)
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
