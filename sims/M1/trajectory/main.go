// Command trajectory throws balls in air with linear and quadratic drag by the fourth-order Runge-Kutta method and
// writes the data for M1, Chapter 2 (Section 2.4, projectiles in air) and Chapter 4 (the fall of coffee filters):
//
//	go run ./M1/trajectory -out M1/trajectory/out
//
// It writes paths.csv, linear.csv, best.csv, fall.csv, fall_speed.csv and summary.json.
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

// Ball is a ball of the example ex:table-tennis-golf.
type Ball struct {
	Name      string  `json:"name"`
	Mass      float64 `json:"mass_kg"`
	Diameter  float64 `json:"diameter_m"`
	Vt        float64 `json:"terminal_speed"`
	Range     float64 `json:"range_m"`
	Time      float64 `json:"time_of_flight_s"`
	Loss      float64 `json:"range_lost"` // the fraction of the vacuum range lost
	Rise      float64 `json:"rise_s"`
	Fall      float64 `json:"fall_s"`
	TopX      float64 `json:"top_x_m"`
	TopY      float64 `json:"top_y_m"`
	TopFrac   float64 `json:"top_fraction_of_range"`
	LandAngle float64 `json:"landing_angle_deg"` // below the horizontal
	LandSpeed float64 `json:"landing_speed"`
	Best      float64 `json:"best_angle_deg"`
}

// Filter is a stack of coffee filters dropped from rest.
type Filter struct {
	N          int     `json:"filters"`
	Mass       float64 `json:"mass_kg"`
	Vt         float64 `json:"terminal_speed"`
	Time       float64 `json:"fall_time_s"`
	TimeExact  float64 `json:"fall_time_exact_s"` // (vt/g) arccosh(e^{g h/vt^2})
	Speed1m    float64 `json:"speed_after_1m_over_vt"`
	LandSpeed  float64 `json:"landing_speed"`
	LandExact  float64 `json:"landing_speed_exact"`
	VacuumTime float64 `json:"fall_time_vacuum_s"`
}

// Summary is the content of summary.json. Speeds are in m/s.
type Summary struct {
	G           float64   `json:"g"`
	CD          float64   `json:"drag_coefficient"`
	Rho         float64   `json:"air_density"`
	Dt          float64   `json:"step_s"`
	V0          float64   `json:"launch_speed"`
	Angle       float64   `json:"launch_angle_deg"`
	VacRange    float64   `json:"vacuum_range_m"`
	VacTime     float64   `json:"vacuum_time_s"`
	VacPathErr  float64   `json:"vacuum_path_error_m"`  // the largest distance of the RK4 points from the parabola, before the landing
	VacRangeErr float64   `json:"vacuum_range_error_m"` // the landing point against v0^2 sin 2 theta/g
	HalfStep    float64   `json:"half_step_range_change_m"`
	Balls       []Ball    `json:"balls"`
	MidVt       float64   `json:"middle_terminal_speed"`
	MidRange    float64   `json:"middle_range_m"`
	MidTopFrac  float64   `json:"middle_top_fraction"`
	LinVt       []float64 `json:"linear_terminal_speeds"`
	LinRange    []float64 `json:"linear_range_rk4_m"`
	LinExact    []float64 `json:"linear_range_exact_m"`
	LinApprox   []float64 `json:"linear_range_first_order_m"`
	LinErr      float64   `json:"linear_largest_error_m"` // RK4 against the exact path, over all the paths
	BestSlope   float64   `json:"best_angle_slope_deg"`   // 1/(3 sqrt 2) radians in degrees
	CDA         float64   `json:"filter_cd_area_m2"`
	FilterMass  float64   `json:"filter_mass_kg"`
	FilterRho   float64   `json:"filter_air_density"`
	Height      float64   `json:"drop_height_m"`
	Filters     []Filter  `json:"filters"`
	FallErr     float64   `json:"fall_largest_error_m_s"` // RK4 speed against vt tanh(g t/vt), before the landing
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "trajectory:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("trajectory", flag.ContinueOnError)
	v0 := fs.Float64("v0", 20, "the launch speed, m/s")
	angle := fs.Float64("angle", 45, "the launch angle above the horizontal, degrees")
	cd := fs.Float64("cd", 0.5, "the drag coefficient of the balls")
	rho := fs.Float64("rho", 1.2, "the density of the air, kg/m^3")
	g := fs.Float64("g", 9.81, "the acceleration of gravity, m/s^2")
	dt := fs.Float64("dt", 1e-3, "the time step, s")
	mid := fs.Float64("vt-mid", 16, "the terminal speed of the middle path, m/s")
	cda := fs.Float64("cda", 0.0135, "C_D A of one coffee filter, m^2")
	fm := fs.Float64("filter-mass", 0.001, "the mass of one coffee filter, kg")
	height := fs.Float64("height", 2, "the height of the drop of the filters, m")
	frho := fs.Float64("filter-rho", 1.204, "the density of the air for the filters, kg/m^3 (M1, Chapter 4)")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *v0 <= 0 || *v0 > 100:
		return fmt.Errorf("need 0 < v0 <= 100 m/s")
	case *angle <= 0 || *angle >= 90:
		return fmt.Errorf("need 0 < angle < 90 degrees")
	case *cd <= 0 || *rho <= 0 || *g <= 0 || *mid <= 0 || *cda <= 0 || *fm <= 0 || *height <= 0 || *frho <= 0:
		return fmt.Errorf("need positive cd, rho, g, vt-mid, cda, filter-mass, filter-rho and height")
	case *dt < 1e-5 || *dt > 0.05:
		return fmt.Errorf("need 1e-5 <= dt <= 0.05 s")
	}
	head := fmt.Sprintf("# trajectory -v0 %g -angle %g -cd %g -rho %g -g %g -dt %g -vt-mid %g -cda %g -filter-mass %g -filter-rho %g -height %g\n",
		*v0, *angle, *cd, *rho, *g, *dt, *mid, *cda, *fm, *frho, *height)
	sum := Summary{G: *g, CD: *cd, Rho: *rho, Dt: *dt, V0: *v0, Angle: *angle, MidVt: *mid, CDA: *cda,
		FilterMass: *fm, FilterRho: *frho, Height: *height}
	every := int(math.Max(1, math.Round(0.01 / *dt))) // a point of the path each 10 ms

	// The vacuum: RK4 is exact for a constant acceleration, so the points lie on the parabola, and only the
	// interpolation of the landing inside the last step has an error.
	th := *angle * math.Pi / 180
	vac := Air{Vacuum, 0, *g}.Fly(*v0, *angle, 0, *dt, 1)
	sum.VacRange, sum.VacTime = *v0**v0*math.Sin(2*th) / *g, 2**v0*math.Sin(th) / *g
	for _, s := range vac.Path[:len(vac.Path)-1] {
		y := s.X*math.Tan(th) - *g*s.X*s.X/(2**v0**v0*math.Cos(th)*math.Cos(th))
		sum.VacPathErr = math.Max(sum.VacPathErr, math.Abs(s.Y-y))
	}
	sum.VacRangeErr = math.Abs(vac.Range() - sum.VacRange)

	// The two balls of the example, the middle path, and the vacuum.
	var b strings.Builder
	b.WriteString(head + "path,vt,t,x,y,vx,vy\n")
	row := func(name string, vt float64, f Flight) {
		for _, s := range f.Path {
			fmt.Fprintf(&b, "%s,%g,%.4f,%.6f,%.6f,%.6f,%.6f\n", name, vt, s.T, s.X, s.Y, s.Vx, s.Vy)
		}
	}
	balls := []Ball{{Name: "golf", Mass: 0.04593, Diameter: 0.04267}, {Name: "table tennis", Mass: 0.0027, Diameter: 0.040}}
	for i := range balls {
		bl := &balls[i]
		bl.Vt = TerminalSpeed(bl.Mass, bl.Diameter, *cd, *rho, *g)
		air := Air{Quadratic, bl.Vt, *g}
		f := air.Fly(*v0, *angle, 0, *dt, every)
		bl.Range, bl.Time = f.Range(), f.Land.T
		bl.Loss = 1 - bl.Range/sum.VacRange
		bl.Rise, bl.Fall = f.Top.T, f.Land.T-f.Top.T
		bl.TopX, bl.TopY, bl.TopFrac = f.Top.X, f.Top.Y, f.Top.X/f.Range()
		bl.LandAngle, bl.LandSpeed = f.LandAngle(), f.LandSpeed()
		bl.Best = air.BestAngle(*v0, *dt, 10, 46, 1e-3)
		row(bl.Name, bl.Vt, f)
		if i == 0 {
			fm := Air{Quadratic, *mid, *g}.Fly(*v0, *angle, 0, *dt, every)
			sum.MidRange, sum.MidTopFrac = fm.Range(), fm.Top.X/fm.Range()
			row("middle", *mid, fm)
		}
	}
	sum.Balls = balls
	tt := Air{Quadratic, balls[1].Vt, *g}
	sum.HalfStep = math.Abs(tt.Fly(*v0, *angle, 0, *dt/2, 0).Range() - balls[1].Range)
	row("vacuum", 0, Air{Vacuum, 0, *g}.Fly(*v0, *angle, 0, *dt, every))

	// Linear drag: RK4 against the exact solution.
	for _, vt := range []float64{100, 40, 20, 10} {
		air := Air{Linear, vt, *g}
		f := air.Fly(*v0, *angle, 0, *dt, 1)
		for _, s := range f.Path[:len(f.Path)-1] {
			x, y := LinearExact(*v0*math.Cos(th), *v0*math.Sin(th), vt, *g, s.T)
			sum.LinErr = math.Max(sum.LinErr, math.Hypot(s.X-x, s.Y-y))
		}
		sum.LinVt = append(sum.LinVt, vt)
		sum.LinRange = append(sum.LinRange, f.Range())
		sum.LinExact = append(sum.LinExact, LinearRange(*v0, *angle, vt, *g))
		sum.LinApprox = append(sum.LinApprox, LinearRangeApprox(*v0, *angle, vt, *g))
		row(fmt.Sprintf("linear %g", vt), vt, air.Fly(*v0, *angle, 0, *dt, every))
	}
	if err := write(*out, "paths.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "vt,range_rk4_m,range_exact_m,range_first_order_m\n")
	for i, vt := range sum.LinVt {
		fmt.Fprintf(&b, "%g,%.6f,%.6f,%.6f\n", vt, sum.LinRange[i], sum.LinExact[i], sum.LinApprox[i])
	}
	if err := write(*out, "linear.csv", b.String()); err != nil {
		return err
	}

	// The best angle against v0/vt, at vt = 10 m/s.
	sum.BestSlope = 180 / math.Pi / (3 * math.Sqrt2)
	b.Reset()
	b.WriteString(head + "v0_over_vt,best_quadratic_deg,best_linear_deg,first_order_linear_deg\n")
	fmt.Fprintf(&b, "0,45,45,45\n")
	for k := 1; k <= 30; k++ {
		r := 0.1 * float64(k)
		// The range is flat near its top, and the landing by a straight line inside the last step has an error
		// of order g dt^2. For short throws the step is made smaller in proportion to v0, so that this error stays
		// below the change of the range over 0.01 degrees.
		h := *dt * math.Min(1, r)
		q := Air{Quadratic, 10, *g}.BestAngle(10*r, h, 10, 46, 1e-3)
		l := Air{Linear, 10, *g}.BestAngle(10*r, h, 5, 46, 1e-3)
		fmt.Fprintf(&b, "%.1f,%.3f,%.3f,%.3f\n", r, q, l, 45-sum.BestSlope*r)
	}
	if err := write(*out, "best.csv", b.String()); err != nil {
		return err
	}

	// Stacks of coffee filters dropped from rest from the height h.
	b.Reset()
	b.WriteString(head + "filters,mass_kg,vt,fall_time_s,fall_time_exact_s,speed_after_1m_over_vt,landing_speed,fall_time_vacuum_s\n")
	var curves []Flight
	for n := 1; n <= 5; n++ {
		m := float64(n) * *fm
		vt := math.Sqrt(2 * m * *g / (*frho * *cda))
		f := Air{Quadratic, vt, *g}.Fly(0, 45, *height, *dt, 1)
		for _, s := range f.Path[:len(f.Path)-1] {
			sum.FallErr = math.Max(sum.FallErr, math.Abs(-s.Vy-vt*math.Tanh(*g*s.T/vt)))
		}
		curves = append(curves, f)
		fl := Filter{N: n, Mass: m, Vt: vt, Time: f.Land.T, TimeExact: FallTime(*height, vt, *g),
			Speed1m: FallSpeed(1, vt, *g) / vt, LandSpeed: -f.Land.Vy, LandExact: FallSpeed(*height, vt, *g),
			VacuumTime: math.Sqrt(2 * *height / *g)}
		sum.Filters = append(sum.Filters, fl)
		fmt.Fprintf(&b, "%d,%g,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f\n", n, m, vt, fl.Time, fl.TimeExact, fl.Speed1m,
			fl.LandSpeed, fl.VacuumTime)
	}
	if err := write(*out, "fall.csv", b.String()); err != nil {
		return err
	}
	b.Reset()
	b.WriteString(head + "t,v_1,v_2,v_3,v_4,v_5,v_free\n")
	step := int(math.Max(1, math.Round(0.01 / *dt)))
	for i := 0; i < len(curves[0].Path)-1; i += step {
		t := float64(i) * *dt
		fmt.Fprintf(&b, "%.3f", t)
		for _, f := range curves {
			if i < len(f.Path)-1 {
				fmt.Fprintf(&b, ",%.6f", 0-f.Path[i].Vy)
			} else {
				b.WriteString(",")
			}
		}
		fmt.Fprintf(&b, ",%.6f\n", *g*t)
	}
	if err := write(*out, "fall_speed.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "vacuum: range %.4f m, time %.4f s; RK4 points off the parabola %.1e m, landing %.1e m\n",
		sum.VacRange, sum.VacTime, sum.VacPathErr, sum.VacRangeErr)
	for _, bl := range balls {
		fmt.Fprintf(w, "%s: vt %.3f m/s, range %.4f m, time %.4f s, lost %.1f%%, rise %.3f s, fall %.3f s, top x %.3f m (%.3f of the range), lands at %.1f deg and %.3f m/s, best angle %.2f deg\n",
			bl.Name, bl.Vt, bl.Range, bl.Time, 100*bl.Loss, bl.Rise, bl.Fall, bl.TopX, bl.TopFrac, bl.LandAngle,
			bl.LandSpeed, bl.Best)
	}
	fmt.Fprintf(w, "vt %g: range %.4f m, top at %.3f of the range; half the step changes the table tennis range by %.1e m\n",
		*mid, sum.MidRange, sum.MidTopFrac, sum.HalfStep)
	for i, vt := range sum.LinVt {
		fmt.Fprintf(w, "linear vt %g: range RK4 %.4f m, exact %.4f m, first order %.4f m\n", vt, sum.LinRange[i],
			sum.LinExact[i], sum.LinApprox[i])
	}
	fmt.Fprintf(w, "linear: RK4 against the exact path %.1e m; slope of the best angle %.3f deg\n", sum.LinErr, sum.BestSlope)
	for _, f := range sum.Filters {
		fmt.Fprintf(w, "%d filters: vt %.4f m/s, fall %.4f s (exact %.4f s, vacuum %.4f s), speed after 1 m %.4f vt\n",
			f.N, f.Vt, f.Time, f.TimeExact, f.VacuumTime, f.Speed1m)
	}
	fmt.Fprintf(w, "filters: RK4 speed against vt tanh(g t/vt) %.1e m/s\n", sum.FallErr)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
