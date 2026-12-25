// Command cycle works out the Otto, Diesel, Stirling and Carnot cycles of an ideal gas and writes the data for T1,
// Chapters 6, 7 and 9:
//
//	go run ./T1/cycle -out T1/cycle/out
//
// It writes corners.csv (the states at the corners, with the work and the heat of each step), paths.csv (the curves
// on the p-V and the T-S diagram), efficiency.csv (against the compression ratio), carnot.csv (the coefficients
// against the temperature of the cold side) and summary.json (the account of each cycle).
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/T1/cycle/model"
)

// Account is the account of one cycle in summary.json.
type Account struct {
	Name       string  `json:"name"`
	Mol        float64 `json:"n_mol"`
	Out        float64 `json:"work_out_J"`
	In         float64 `json:"heat_in_J"`
	Back       float64 `json:"heat_out_J"`
	Efficiency float64 `json:"efficiency"`
	Carnot     float64 `json:"carnot_limit"` // 1 - Tc/Th of the lowest and the highest temperature of the cycle
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "cycle:", err)
		os.Exit(1)
	}
}

type named struct {
	name string
	c    model.Cycle
}

// book gives the cycles that Chapter 6 draws: 0.020 mol of air in the Otto and Diesel cycles, a toy Stirling engine
// with and without a regenerator, and a Carnot cycle.
func book(gamma, r, t3, rd, rho float64) ([]named, error) {
	mol := func(p, v, t float64) model.Gas { return model.Gas{N: p * v / (model.R * t), Gamma: gamma} }
	air, toy := mol(100e3, 0.5e-3, 300), mol(101e3, 82e-6, 318)
	var out []named
	var errs []error
	add := func(name string, c model.Cycle, err error) {
		out = append(out, named{name, c})
		if err != nil {
			errs = append(errs, fmt.Errorf("%s: %w", name, err))
		}
	}
	c, err := model.Otto(air, 0.5e-3, 300, r, t3)
	add("otto", c, err)
	c, err = model.Diesel(air, 0.5e-3, 300, rd, rho)
	add("diesel", c, err)
	c, err = model.Stirling(toy, 80e-6, 82e-6, 293, 343, true)
	add("stirling", c, err)
	c, err = model.Stirling(toy, 80e-6, 82e-6, 293, 343, false)
	add("stirling-no-regenerator", c, err)
	c, err = model.Carnot(mol(400e3, 1e-3, 500), 1e-3, 2e-3, 300, 500)
	add("carnot", c, err)
	return out, errors.Join(errs...)
}

// run parses the flags in args, works out the cycles, prints their accounts to w and writes the files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("cycle", flag.ContinueOnError)
	gamma := fs.Float64("gamma", 1.4, "the ratio of the heat capacities of the gas")
	r := fs.Float64("r", 10, "the compression ratio of the Otto cycle")
	t3 := fs.Float64("t3", 2500, "the highest temperature of the Otto cycle (K)")
	rd := fs.Float64("rd", 18, "the compression ratio of the Diesel cycle")
	rho := fs.Float64("rho", 2, "the cutoff ratio of the Diesel cycle")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the accounts")
	if err := fs.Parse(args); err != nil {
		return err
	}
	all, err := book(*gamma, *r, *t3, *rd, *rho)
	if err != nil {
		return err
	}
	head := fmt.Sprintf("# cycle -gamma %g -r %g -t3 %g -rd %g -rho %g\n", *gamma, *r, *t3, *rd, *rho)
	var sum []Account
	var corners, paths strings.Builder
	corners.WriteString(head + "cycle,step,kind,p_Pa,V_m3,T_K,W_J,Q_J\n")
	paths.WriteString(head + "cycle,p_Pa,V_m3,T_K,S_J_K\n")
	for _, x := range all {
		t := x.c.Total()
		a := Account{x.name, x.c.Gas.N, t.Out, t.In, t.Back, t.Efficiency(), 1 - x.c.Tc/x.c.Th}
		sum = append(sum, a)
		fmt.Fprintf(w, "%-24s work out %8.4g J, heat in %8.4g J, efficiency %.4f, Carnot limit %.4f\n", a.Name, a.Out, a.In, a.Efficiency, a.Carnot)
		for i, s := range x.c.Steps {
			fmt.Fprintf(&corners, "%s,%d,%s,%.6g,%.6g,%.6g,%.6g,%.6g\n", x.name, i+1, s.Kind, s.A.P, s.A.V, s.A.T, s.W, s.Q)
		}
		for _, p := range x.c.Path(24) {
			fmt.Fprintf(&paths, "%s,%.6g,%.6g,%.6g,%.6g\n", x.name, p[0], p[1], p[2], p[3])
		}
	}
	if *out == "" {
		return nil
	}

	var eff, cop strings.Builder
	eff.WriteString(head + "r,otto,diesel\n")
	gas := model.Gas{N: 0.02, Gamma: *gamma}
	for k := 4; k <= 48; k++ {
		x := float64(k) / 2
		if x <= *rho {
			continue
		}
		d, err := model.Diesel(gas, 5e-4, 300, x, *rho)
		if err != nil {
			return err
		}
		// the efficiency of the Otto cycle does not depend on its highest temperature; take that of the Diesel cycle
		o, err := model.Otto(gas, 5e-4, 300, x, d.Th)
		if err != nil {
			return err
		}
		fmt.Fprintf(&eff, "%g,%.6f,%.6f\n", x, o.Total().Efficiency(), d.Total().Efficiency())
	}
	cop.WriteString(head + "Tc_K,Th_K,efficiency,fridge,heat_pump\n")
	for tc := 250.0; tc <= 290; tc += 2 {
		c, err := model.Carnot(gas, 1e-3, 2e-3, tc, 293)
		if err != nil {
			return err
		}
		b := c.Reversed().Total()
		fmt.Fprintf(&cop, "%g,293,%.6f,%.4f,%.4f\n", tc, c.Total().Efficiency(), b.Cooling(), b.Heating())
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	for _, f := range [][2]string{{"corners.csv", corners.String()}, {"paths.csv", paths.String()},
		{"efficiency.csv", eff.String()}, {"carnot.csv", cop.String()}, {"summary.json", string(js) + "\n"}} {
		if err := write(*out, f[0], f[1]); err != nil {
			return err
		}
	}
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
