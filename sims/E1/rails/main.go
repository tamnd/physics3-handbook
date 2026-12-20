// Command rails moves a rod on two rails in a magnetic field, by RK4, and checks the energy at each step: the
// kinetic energy, the heat in the resistor, the work of the push and the energy from the battery. It writes the data
// for E1, Chapter 10 (Faraday's law), Problem 10.17:
//
//	go run ./E1/rails -out E1/rails/out
//
// The default rod is the one of the worked example: m = 0.10 kg, B = 0.50 T, rails 0.20 m apart and R = 0.50 Ohm,
// so tau = m R/(B^2 L^2) = 5.0 s. The program runs four cases: the rod that coasts from 2.0 m/s, the same rod with
// the wrong sign in Faraday's law, the rod pushed from rest by a constant force of 0.040 N, and the rod driven from
// rest by a battery of 0.20 V (a simple motor). It writes coast.csv, wrong.csv, push.csv, motor.csv, steps.csv (the
// error of RK4 and of Euler's method against the step) and summary.json.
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
)

// Case is one run in summary.json. Energies are in J, speeds in m/s, distances in m and charges in C.
type Case struct {
	Name       string  `json:"name"`
	V0         float64 `json:"v0"`
	F          float64 `json:"push"`
	E0         float64 `json:"emf"`
	Sign       float64 `json:"sign"`
	End        float64 `json:"end"` // s
	VEnd       float64 `json:"v_end"`
	VEndF      float64 `json:"v_end_exact"`
	XEnd       float64 `json:"x_end"`
	XEndF      float64 `json:"x_end_exact"`
	K0         float64 `json:"k0"`
	KEnd       float64 `json:"k_end"`
	Heat       float64 `json:"heat"`
	HeatF      float64 `json:"heat_exact"`
	Work       float64 `json:"work"`
	Supplied   float64 `json:"supplied"`
	Q          float64 `json:"charge"`
	Imbalance  float64 `json:"imbalance"`     // K + heat - K0 - work - supplied at the end
	MaxImb     float64 `json:"max_imbalance"` // the largest abs value of the imbalance in the run
	MaxVErr    float64 `json:"max_v_error"`   // the largest difference from the exact speed
	MaxHeatErr float64 `json:"max_heat_error"`
}

// Summary is the content of summary.json.
type Summary struct {
	M          float64 `json:"m"`
	B          float64 `json:"b"`
	L          float64 `json:"l"`
	R          float64 `json:"r"`
	Tau        float64 `json:"tau"`
	Steps      int     `json:"steps_per_tau"`
	Cases      []Case  `json:"cases"`
	VAtTau     float64 `json:"coast_v_at_tau_over_v0"`     // 1/e
	Distance   float64 `json:"coast_distance_over_v0_tau"` // 1 - e^{-end/tau}
	HeatOverK0 float64 `json:"coast_heat_over_k0"`         // 1 - e^{-2 end/tau}
	Terminal   float64 `json:"push_terminal_speed"`        // F R/(B^2 L^2)
	PushPower  float64 `json:"push_power_end"`             // F v at the end
	HeatPower  float64 `json:"push_heat_rate_end"`         // I^2 R at the end
	MotorVf    float64 `json:"motor_terminal_speed"`       // E0/(B L)
	Momentum   float64 `json:"motor_blq_over_mv"`          // B L q/(m v), 1
	MotorSplit float64 `json:"motor_heat_over_supplied"`   // tends to 1/2
	OrderRK4   float64 `json:"order_rk4"`
	OrderEuler float64 `json:"order_euler"`
	EulerImb   float64 `json:"euler_imbalance_10"` // the imbalance of Euler's method at 2 tau, with 10 steps in each tau, J
	RK4Imb     float64 `json:"rk4_imbalance_10"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "rails:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, integrates, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("rails", flag.ContinueOnError)
	m := fs.Float64("m", 0.10, "the mass of the rod, kg")
	b := fs.Float64("b", 0.50, "the field, T")
	l := fs.Float64("l", 0.20, "the distance between the rails, m")
	r := fs.Float64("r", 0.50, "the resistance, Ohm")
	v0 := fs.Float64("v0", 2.0, "the speed at the start of the coast, m/s")
	push := fs.Float64("push", 0.040, "the constant push on the rod from rest, N")
	emf := fs.Float64("emf", 0.20, "the emf of the battery that drives the rod from rest, V")
	steps := fs.Int("steps", 1000, "the RK4 steps in each tau")
	end := fs.Float64("end", 6, "the end of the coast, the push and the motor, in units of tau")
	wrongEnd := fs.Float64("wrong-end", 2, "the end of the run with the wrong sign, in units of tau")
	every := fs.Int("every", 10, "keep one point in this many steps")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *m <= 0 || *b <= 0 || *l <= 0 || *r <= 0 || *v0 <= 0 || *push <= 0 || *emf <= 0 {
		return fmt.Errorf("need positive m, b, l, r, v0, push and emf")
	}
	if *steps < 10 || *end < 3 || *wrongEnd <= 0 || *every < 1 {
		return fmt.Errorf("need steps >= 10, end >= 3, wrong-end > 0 and every >= 1")
	}
	base := Rod{M: *m, B: *b, L: *l, R: *r, Sign: 1}
	tau := base.Tau()
	sum := Summary{M: *m, B: *b, L: *l, R: *r, Tau: tau, Steps: *steps}
	head := fmt.Sprintf("# rails -m %g -b %g -l %g -r %g -v0 %g -push %g -emf %g -steps %d (tau = %.6g s)\n", *m, *b,
		*l, *r, *v0, *push, *emf, *steps, tau)
	cols := "t,x,v,v_exact,i,k,heat,heat_exact,work,supplied,q,imbalance\n"

	type spec struct {
		name     string
		v0, f, e float64
		sign     float64
		end      float64
	}
	specs := []spec{
		{"coast", *v0, 0, 0, 1, *end},
		{"wrong", *v0, 0, 0, -1, *wrongEnd},
		{"push", 0, *push, 0, 1, *end},
		{"motor", 0, 0, *emf, 1, *end},
	}
	for _, sp := range specs {
		rod := base
		rod.F, rod.E0, rod.Sign = sp.f, sp.e, sp.sign
		c := Case{Name: sp.name, V0: sp.v0, F: sp.f, E0: sp.e, Sign: sp.sign, End: sp.end * tau, K0: rod.Kinetic(sp.v0)}
		var sb strings.Builder
		sb.WriteString(head + cols)
		n := int(math.Round(sp.end * float64(*steps)))
		k := 0
		last := rod.Run(sp.v0, sp.end*tau, n, false, func(t float64, s State) {
			ex := rod.Exact(sp.v0, t)
			imb := rod.Imbalance(sp.v0, s)
			c.MaxVErr = math.Max(c.MaxVErr, math.Abs(s.V-ex.V))
			c.MaxHeatErr = math.Max(c.MaxHeatErr, math.Abs(s.Heat-ex.Heat))
			c.MaxImb = math.Max(c.MaxImb, math.Abs(imb))
			if k%*every == 0 {
				fmt.Fprintf(&sb, "%.6g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%.3e\n", t, s.X, s.V, ex.V,
					rod.Current(s.V), rod.Kinetic(s.V), s.Heat, ex.Heat, s.Work, s.Supplied, s.Q, imb)
			}
			k++
		})
		ex := rod.Exact(sp.v0, sp.end*tau)
		c.VEnd, c.VEndF, c.XEnd, c.XEndF = last.V, ex.V, last.X, ex.X
		c.KEnd, c.Heat, c.HeatF = rod.Kinetic(last.V), last.Heat, ex.Heat
		c.Work, c.Supplied, c.Q, c.Imbalance = last.Work, last.Supplied, last.Q, rod.Imbalance(sp.v0, last)
		switch sp.name {
		case "coast":
			sum.VAtTau = rod.Run(sp.v0, tau, *steps, false, nil).V / sp.v0
			sum.Distance = last.X / (sp.v0 * tau)
			sum.HeatOverK0 = last.Heat / c.K0
		case "push":
			sum.Terminal = rod.Terminal()
			i := rod.Current(last.V)
			sum.PushPower, sum.HeatPower = rod.F*last.V, i*i*rod.R
		case "motor":
			sum.MotorVf = rod.Terminal()
			sum.Momentum = rod.B * rod.L * last.Q / (rod.M * last.V)
			sum.MotorSplit = last.Heat / last.Supplied
		}
		sum.Cases = append(sum.Cases, c)
		if err := write(*out, sp.name+".csv", sb.String()); err != nil {
			return err
		}
	}

	// The error of the coast at t = 2 tau against the steps in each tau, for RK4 and for Euler's method.
	var sb strings.Builder
	sb.WriteString(head + "steps_per_tau,h_over_tau,v_error_rk4,imbalance_rk4,v_error_euler,imbalance_euler\n")
	exV := base.Exact(*v0, 2*tau).V
	ns := []int{5, 10, 20, 40, 80, 160, 320}
	var e1, e2 [2]float64
	for j, n := range ns {
		sr := base.Run(*v0, 2*tau, 2*n, false, nil)
		se := base.Run(*v0, 2*tau, 2*n, true, nil)
		er, ee := math.Abs(sr.V-exV), math.Abs(se.V-exV)
		fmt.Fprintf(&sb, "%d,%g,%.6e,%.6e,%.6e,%.6e\n", n, 1/float64(n), er, base.Imbalance(*v0, sr), ee,
			base.Imbalance(*v0, se))
		if n == 10 {
			sum.RK4Imb, sum.EulerImb = base.Imbalance(*v0, sr), base.Imbalance(*v0, se)
		}
		if j == len(ns)-2 {
			e1 = [2]float64{er, ee}
		}
		if j == len(ns)-1 {
			e2 = [2]float64{er, ee}
		}
	}
	sum.OrderRK4, sum.OrderEuler = math.Log2(e1[0]/e2[0]), math.Log2(e1[1]/e2[1])
	if err := write(*out, "steps.csv", sb.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "tau = %.6g s\n", tau)
	for _, c := range sum.Cases {
		fmt.Fprintf(w, "%s: v %.9g m/s (exact %.9g), x %.9g m (exact %.9g), K0 %.6g J, K %.6g J, heat %.9g J "+
			"(exact %.9g), work %.6g J, battery %.6g J, charge %.6g C, imbalance %.2e J (largest %.2e), speed error "+
			"%.2e, heat error %.2e\n", c.Name, c.VEnd, c.VEndF, c.XEnd, c.XEndF, c.K0, c.KEnd, c.Heat, c.HeatF, c.Work,
			c.Supplied, c.Q, c.Imbalance, c.MaxImb, c.MaxVErr, c.MaxHeatErr)
	}
	fmt.Fprintf(w, "coast: v(tau)/v0 %.9f, distance/(v0 tau) %.9f, heat/K0 %.9f\n", sum.VAtTau, sum.Distance,
		sum.HeatOverK0)
	fmt.Fprintf(w, "push: terminal %.6g m/s, push power %.6g W, heat rate %.6g W\n", sum.Terminal, sum.PushPower,
		sum.HeatPower)
	fmt.Fprintf(w, "motor: terminal %.6g m/s, B L q/(m v) %.9f, heat/battery %.6f\n", sum.MotorVf, sum.Momentum,
		sum.MotorSplit)
	fmt.Fprintf(w, "order: RK4 %.3f, Euler %.3f; imbalance at 2 tau with 10 steps per tau: RK4 %.2e J, Euler "+
		"%.2e J\n", sum.OrderRK4, sum.OrderEuler, sum.RK4Imb, sum.EulerImb)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
