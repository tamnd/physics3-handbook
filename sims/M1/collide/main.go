// Command collide makes collisions of two bodies on a line and in a plane, in the lab and in the centre-of-mass
// frame, and an event-driven gas of smooth hard discs in a box whose edges wrap around (M1, Chapter 7, and the carts
// of Chapter 5).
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

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "collide:", err)
		os.Exit(1)
	}
}

// Example is one worked example of the chapter, with the values that the program computes.
type Example struct {
	Name   string             `json:"name"`
	Values map[string]float64 `json:"values"`
}

// Summary is written to summary.json.
type Summary struct {
	Discs           int        `json:"discs"`
	Radius          float64    `json:"radius"`
	AreaFraction    float64    `json:"area_fraction"`
	Seed            uint64     `json:"seed"`
	Collisions      int        `json:"collisions"`
	Restitution     float64    `json:"restitution"`
	Time            float64    `json:"time"`
	MomentumStart   [2]float64 `json:"momentum_start"`
	MomentumError   float64    `json:"momentum_error"`
	EnergyRatio     float64    `json:"energy_ratio"`
	EnergyBalance   float64    `json:"energy_balance_error"`
	ElasticEnergy   float64    `json:"elastic_energy_error"`
	HalfTime        float64    `json:"half_energy_time"`
	ElasticTime     float64    `json:"elastic_time"`
	ClosestOverDiam float64    `json:"closest_over_diameter"`
	SpeedMin        float64    `json:"elastic_speed_min"`
	SpeedMax        float64    `json:"elastic_speed_max"`
	Examples        []Example  `json:"examples"`
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("collide", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 30, "number of discs")
	radius := fs.Float64("radius", 0.04, "radius of a disc, in units of the side of the box")
	e := fs.Float64("e", 0.9, "coefficient of restitution of the discs for the inelastic run")
	ncoll := fs.Int("collisions", 200, "collisions of the inelastic run")
	seed := fs.Uint64("seed", 6, "seed of the start of the discs")
	out := fs.String("out", "out", "output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *n < 2 || *n > 1000:
		return fmt.Errorf("-n must be from 2 to 1000, not %d", *n)
	case *radius <= 0 || *radius >= 0.25:
		return fmt.Errorf("-radius must be in (0, 0.25), not %g", *radius)
	case *e < 0 || *e > 1:
		return fmt.Errorf("-e must be from 0 to 1, not %g", *e)
	case *ncoll < 1 || *ncoll > 100000:
		return fmt.Errorf("-collisions must be from 1 to 100000, not %d", *ncoll)
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	cmd := "# collide " + strings.Join(args, " ")
	if len(args) == 0 {
		cmd = "# collide"
	}
	var b strings.Builder

	// The velocities after a collision with body 2 at rest, against the mass ratio q = m2/m1 (eq:elastic-at-rest and
	// eq:collision-e).
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "q,v1f_e1,v2f_e1,v1f_e05,v2f_e05,v1f_e0,v2f_e0")
	for i := 0; i <= 200; i++ {
		q := math.Pow(10, -2+4*float64(i)/200)
		fmt.Fprintf(&b, "%.6g", q)
		for _, ee := range []float64{1, 0.5, 0} {
			v1, v2 := Collide1D(1, q, 1, 0, ee)
			fmt.Fprintf(&b, ",%.6f,%.6f", v1, v2)
		}
		fmt.Fprintln(&b)
	}
	if err := write(*out, "line.csv", b.String()); err != nil {
		return err
	}

	// One collision seen from frames that move at the speed u, from 0 to the speed of the centre of mass: the carts of
	// ex:elastic-two-carts with e = 1 and e = 0.5.
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "e,u,v1i,v2i,v1f,v2f,p_before,p_after,k_before,k_after,v_rel_before,v_rel_after")
	m1, m2, u1, u2 := 2.0, 1.0, 3.0, 0.0
	vcm, _ := CM(m1, m2, u1, u2)
	for _, ee := range []float64{1, 0.5} {
		v1, v2 := Collide1D(m1, m2, u1, u2, ee)
		for i := 0; i <= 20; i++ {
			u := vcm * float64(i) / 20
			a1, a2, c1, c2 := u1-u, u2-u, v1-u, v2-u
			fmt.Fprintf(&b, "%g,%.4f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f\n", ee, u, a1, a2, c1, c2,
				m1*a1+m2*a2, m1*c1+m2*c2, 0.5*m1*a1*a1+0.5*m2*a2*a2, 0.5*m1*c1*c1+0.5*m2*c2*c2, a2-a1, c2-c1)
		}
	}
	if err := write(*out, "frames.csv", b.String()); err != nil {
		return err
	}

	// Smooth discs: the angles and the speeds against the impact parameter, for body 2 at rest.
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "m1_over_m2,b_over_d,theta_cm_deg,theta1_deg,theta1_formula_deg,theta2_deg,v1f,v2f")
	for _, r := range []float64{0.5, 1, 2, 4} {
		for i := 0; i <= 100; i++ {
			bd := float64(i) / 100
			f1, f2 := Hit(r, 1, 1, bd, 1)
			th1 := f1.Angle()
			if f1.Norm() < 1e-12 {
				th1 = 0
			}
			fmt.Fprintf(&b, "%g,%.2f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f\n", r, bd, CMAngle(bd), th1,
				LabAngle(CMAngle(bd), r, 1), -f2.Angle(), f1.Norm(), f2.Norm())
		}
	}
	if err := write(*out, "discs2.csv", b.String()); err != nil {
		return err
	}

	// The gas of discs: e < 1 for ncoll collisions, and e = 1 up to the same time, from the same start.
	soft, err := NewBox(*n, *radius, *e, 1, 1, *seed)
	if err != nil {
		return err
	}
	hard, _ := NewBox(*n, *radius, 1, 1, 1, *seed)
	start := snapshot(soft)
	p0, k0 := soft.Momentum(), soft.Kinetic()
	var sum Summary
	sum.Discs, sum.Radius, sum.Seed, sum.Collisions, sum.Restitution = *n, *radius, *seed, *ncoll, *e
	sum.AreaFraction = float64(*n) * math.Pi * *radius * *radius
	sum.MomentumStart = [2]float64{p0.X / float64(*n), p0.Y / float64(*n)}
	sum.ClosestOverDiam = math.Inf(1)
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "e,collision,t,px_per_disc,py_per_disc,k_over_k0")
	fmt.Fprintf(&b, "%g,0,0,%.12f,%.12f,1\n", *e, p0.X/float64(*n), p0.Y/float64(*n))
	lost := 0.0
	for range *ncoll {
		_, _, dk, err := soft.Step()
		if err != nil {
			return err
		}
		lost += dk
		if sum.HalfTime == 0 && soft.Kinetic() <= 0.5*k0 {
			sum.HalfTime = soft.T
		}
		p := soft.Momentum()
		sum.MomentumError = math.Max(sum.MomentumError, p.Sub(p0).Norm()/float64(*n))
		sum.ClosestOverDiam = math.Min(sum.ClosestOverDiam, soft.Closest()/(2**radius))
		fmt.Fprintf(&b, "%g,%d,%.6f,%.12f,%.12f,%.9f\n", *e, soft.N, soft.T, p.X/float64(*n), p.Y/float64(*n),
			soft.Kinetic()/k0)
	}
	sum.Time, sum.EnergyRatio = soft.T, soft.Kinetic()/k0
	sum.EnergyBalance = math.Abs(k0-lost-soft.Kinetic()) / k0
	fmt.Fprintf(&b, "1,0,0,%.12f,%.12f,1\n", p0.X/float64(*n), p0.Y/float64(*n))
	for hard.T < soft.T {
		save := *hard
		save.X, save.V = append([]Vec(nil), hard.X...), append([]Vec(nil), hard.V...)
		if _, _, _, err := hard.Step(); err != nil {
			return err
		}
		if hard.T > soft.T {
			*hard = save
			break
		}
		p := hard.Momentum()
		sum.MomentumError = math.Max(sum.MomentumError, p.Sub(p0).Norm()/float64(*n))
		sum.ElasticEnergy = math.Max(sum.ElasticEnergy, math.Abs(hard.Kinetic()/k0-1))
		sum.ClosestOverDiam = math.Min(sum.ClosestOverDiam, hard.Closest()/(2**radius))
		fmt.Fprintf(&b, "1,%d,%.6f,%.12f,%.12f,%.12f\n", hard.N, hard.T, p.X/float64(*n), p.Y/float64(*n),
			hard.Kinetic()/k0)
	}
	if err := write(*out, "gas.csv", b.String()); err != nil {
		return err
	}
	sum.ElasticTime = hard.T
	sum.SpeedMin, sum.SpeedMax = math.Inf(1), 0
	for _, v := range hard.V {
		sum.SpeedMin, sum.SpeedMax = math.Min(sum.SpeedMin, v.Norm()), math.Max(sum.SpeedMax, v.Norm())
	}
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "state,disc,x,y,vx,vy")
	b.WriteString(rows("start", start))
	b.WriteString(rows("elastic", snapshot(hard)))
	b.WriteString(rows("inelastic", snapshot(soft)))
	if err := write(*out, "snapshots.csv", b.String()); err != nil {
		return err
	}

	sum.Examples = examples()
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "gas of %d discs: momentum error %.1e, e = %g: K/K0 = %.3f after %d collisions (t = %.3f); e = 1: K error %.1e, %d collisions\n",
		*n, sum.MomentumError, *e, sum.EnergyRatio, *ncoll, sum.Time, sum.ElasticEnergy, hard.N)
	for _, ex := range sum.Examples {
		fmt.Fprintf(w, "%s: %v\n", ex.Name, ex.Values)
	}
	return nil
}

func snapshot(b *Box) [][4]float64 {
	s := make([][4]float64, len(b.X))
	for i := range b.X {
		s[i] = [4]float64{b.X[i].X, b.X[i].Y, b.V[i].X, b.V[i].Y}
	}
	return s
}

func rows(state string, s [][4]float64) string {
	var b strings.Builder
	for i, r := range s {
		fmt.Fprintf(&b, "%s,%d,%.6f,%.6f,%.6f,%.6f\n", state, i, r[0], r[1], r[2], r[3])
	}
	return b.String()
}

// examples computes the worked examples of M1 Chapters 5 and 7 with the functions of the program.
func examples() []Example {
	var out []Example
	// ex:sticky-cars: 1200 kg at 15.0 m/s hits 1500 kg at rest and sticks.
	v, _ := Collide1D(1200, 1500, 15, 0, 0)
	k0, k1 := 0.5*1200*15*15, 0.5*2700*v*v
	out = append(out, Example{"sticky cars", map[string]float64{"v_f": v, "k_before_kJ": k0 / 1000,
		"k_after_kJ": k1 / 1000, "lost_kJ": (k0 - k1) / 1000, "lost_fraction": (k0 - k1) / k0}})
	// ex:elastic-two-carts: 2.0 kg at 3.0 m/s hits 1.0 kg at rest, e = 1.
	v1, v2 := Collide1D(2, 1, 3, 0, 1)
	vcm, mu := CM(2, 1, 3, 0)
	out = append(out, Example{"elastic carts", map[string]float64{"v1f": v1, "v2f": v2, "v_cm": vcm, "mu": mu,
		"k_cm": 0.5 * 3 * vcm * vcm, "k_rel": 0.5 * mu * 9}})
	// ex:head-on-vs-wall: two equal cars at +-v stop; the energy that each car loses, in units of m v^2 / 2.
	_, mu = CM(1, 1, 1, -1)
	out = append(out, Example{"head on", map[string]float64{"k_rel_per_car": 0.5 * mu * 4 / 2 / 0.5,
		"wall_at_2v": 0.5 * 4 / 0.5}})
	// chk:cm-frame 3: two balls of 2.0 kg at 3.0 m/s toward each other, e = 0.60.
	a1, a2 := Collide1D(2, 2, 3, -3, 0.6)
	_, mu = CM(2, 2, 3, -3)
	out = append(out, Example{"two balls e 0.6", map[string]float64{"v1f": a1, "v2f": a2,
		"lost_J": 0.5*2*9*2 - 0.5*2*(a1*a1+a2*a2), "lost_formula_J": (1 - 0.36) * 0.5 * mu * 36}})
	// ex:half-ball-hit: b/d = 0.5, 2.0 m/s, equal balls.
	f1, f2 := Hit(1, 1, 2, 0.5, 1)
	out = append(out, Example{"half-ball hit", map[string]float64{"theta1_deg": f1.Angle(),
		"theta2_deg": -f2.Angle(), "v1f": f1.Norm(), "v2f": f2.Norm(), "right_angle_deg": f1.Angle() - f2.Angle()}})
	// ex:alpha-electron: the largest lab angle, by a search over b/d, against asin(m2/m1).
	const malpha, me = 6.645e-27, 9.1093837139e-31
	best := 0.0
	for i := 0; i <= 200000; i++ {
		f, _ := Hit(malpha, me, 1, float64(i)/200000, 1)
		best = math.Max(best, math.Abs(math.Atan2(f.Y, f.X)))
	}
	out = append(out, Example{"alpha on electron", map[string]float64{"theta_max_rad": best,
		"asin_ratio_rad": math.Asin(me / malpha), "theta_max_deg": best * 180 / math.Pi}})
	// exr:stacked-balls: a tennis ball of 58 g on a basketball of 600 g, both at the speed 1; the floor reverses the
	// basketball first.
	_, t := Collide1D(0.600, 0.058, 1, -1, 1)
	out = append(out, Example{"ball stack", map[string]float64{"tennis_speed": t, "height_ratio": t * t}})
	// M1 Chapter 5, the opening: car A at 0.80 m/s sticks to car B at rest, masses 0.152 and 0.148 kg.
	c, _ := Collide1D(0.152, 0.148, 0.80, 0, 0)
	out = append(out, Example{"carts of chapter 5", map[string]float64{"v_after": c,
		"p_before": 0.152 * 0.80, "p_after": 0.300 * c, "k_kept": 0.300 * c * c / (0.152 * 0.64)}})
	return out
}

func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
