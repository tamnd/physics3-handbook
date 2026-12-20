// Command doppler counts the crests of sound from a moving source at a moving observer, and writes the data for
// M2, Chapter 11:
//
//	go run ./M2/doppler -out M2/doppler/out
//
// The source sends one crest in each period. Each crest is a circle that grows at the speed of sound round the
// point where the source was when it sent the crest. The program finds the time when each crest meets the observer,
// and the frequency that the observer measures is one over the time between two crests. It compares the result
// with the Doppler formula for a source and an observer on a line, for a car that passes at a distance and for a
// phone that moves on a circle (the lab of the chapter), and it finds the half angle of the Mach cone. It writes
// ratio.csv, car.csv, crests.csv, lab.csv, trace.csv and summary.json.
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

// The lab lab:wsp-doppler-swing: the simulated readings that the chapter prints, and the model behind them.
const (
	gravity = 9.81   // m/s^2
	labV    = 340.0  // m/s, air at 15 C
	labDV   = 1.2    // m/s, the uncertainty of v for 2 C
	labF    = 4000.6 // Hz, the tone as phone B reads it at rest
	labEll  = 1.50   // m, from the axis of the body to the middle of the phone
	labDEll = 0.05   // m, the uncertainty of ell
	labD    = 4.0    // m, from the axis to phone B
	labDTen = 0.2    // s, the uncertainty of the time of ten turns
	labT2   = 1.45   // s, the true period of run 2 in the model
	labPh   = -2.3   // rad, the phase of run 2 in the figures of the chapter
)

// labRun is one run of the table of readings: the time of ten turns and five largest and five smallest frequencies.
type labRun struct {
	Ten      float64
	Max, Min []float64
}

var labRuns = []labRun{
	{17.8, []float64{4054, 4055, 4052, 4051, 4053}, []float64{3950, 3951, 3947, 3947, 3950}},
	{14.6, []float64{4076, 4075, 4073, 4073, 4077}, []float64{3930, 3929, 3928, 3930, 3930}},
	{11.9, []float64{4092, 4093, 4093, 4094, 4093}, []float64{3910, 3914, 3911, 3913, 3911}},
}

// LabRow is one row of the analysis of the lab.
type LabRow struct {
	T      float64 `json:"period_s"`
	Droop  float64 `json:"droop_deg"`
	R      float64 `json:"radius_m"`
	UCirc  float64 `json:"u_circ_m_per_s"`
	DUCirc float64 `json:"u_circ_uncertainty_m_per_s"`
	FMax   float64 `json:"f_max_Hz"`
	SMax   float64 `json:"f_max_uncertainty_Hz"`
	FMin   float64 `json:"f_min_Hz"`
	SMin   float64 `json:"f_min_uncertainty_Hz"`
	F      float64 `json:"f_Hz"`
	UD     float64 `json:"u_D_m_per_s"`
	DUD    float64 `json:"u_D_uncertainty_m_per_s"`
}

// Summary is the content of summary.json.
type Summary struct {
	V             float64   `json:"sound_speed_m_per_s"`
	Horn          float64   `json:"horn_Hz"`
	Car           float64   `json:"car_m_per_s"`
	Approach      float64   `json:"car_approach_Hz"` // by counting crests on a line
	Recede        float64   `json:"car_recede_Hz"`
	Drop          float64   `json:"car_drop_Hz"`
	DropRatio     float64   `json:"car_ratio"`
	Driver        float64   `json:"driver_toward_parked_car_Hz"`
	LineErr       float64   `json:"line_max_rel_error"` // crests against eq:wsp-doppler, on a line
	Wind          float64   `json:"wind_Hz"`
	SourceHalf    float64   `json:"ratio_source_half_v"`
	ObserverHalf  float64   `json:"ratio_observer_half_v"`
	Distances     []float64 `json:"car_distances_m"`
	FallWidth     []float64 `json:"car_fall_s"` // between the angles 45 and 135 degrees, by the heard frequency
	AngleErr      float64   `json:"car_angle_max_rel_error"`
	FrontSpacing  float64   `json:"mach_half_front_spacing"` // in units of v T
	BackSpacing   float64   `json:"mach_half_back_spacing"`
	MachTwo       float64   `json:"mach_two_angle_deg"`
	MachOnePtTwo  float64   `json:"mach_1_2_angle_deg"`
	Lab           []LabRow  `json:"lab"`
	TraceU        float64   `json:"trace_speed_m_per_s"`
	TraceMax      float64   `json:"trace_f_max_Hz"`
	TraceMin      float64   `json:"trace_f_min_Hz"`
	TraceMaxExact float64   `json:"trace_f_max_exact_Hz"`
	TraceMinExact float64   `json:"trace_f_min_exact_Hz"`
	Fall          float64   `json:"trace_fall_s"`
	Rise          float64   `json:"trace_rise_s"`
	OnePhoneU     float64   `json:"one_phone_u_D_m_per_s"`
	OnePhoneF     float64   `json:"one_phone_f_Hz"`
	OnePhoneMean  float64   `json:"one_phone_mean_Hz"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "doppler:", err)
		os.Exit(1)
	}
}

// onLine counts crests from a source that starts at x = 0 and moves at vsrc toward an observer that starts at
// x = 100 v T and moves at vobs toward the source, and gives the frequency between the crests n and n + 1.
func onLine(f, v, vobs, vsrc float64, n int) float64 {
	src := Straight(Vec{}, Vec{vsrc, 0})
	obs := Straight(Vec{100 * v / f, 0}, Vec{-vobs, 0})
	_, _, fr := Heard(src, obs, v, f, 0, n+1)
	return fr[n]
}

// extremes finds the times of the local largest and smallest values of y (on a sampled curve) after t0.
func extremes(t, y []float64, t0 float64) (tmax, tmin []float64) {
	for i := 1; i+1 < len(y); i++ {
		if t[i] < t0 {
			continue
		}
		if y[i] > y[i-1] && y[i] >= y[i+1] {
			tmax = append(tmax, t[i])
		}
		if y[i] < y[i-1] && y[i] <= y[i+1] {
			tmin = append(tmin, t[i])
		}
	}
	return tmax, tmin
}

// cross gives the first time at which y passes the level, by linear interpolation.
func cross(t, y []float64, level float64) float64 {
	for i := 1; i < len(y); i++ {
		if (y[i-1]-level)*(y[i]-level) <= 0 && y[i] != y[i-1] {
			return t[i-1] + (level-y[i-1])*(t[i]-t[i-1])/(y[i]-y[i-1])
		}
	}
	return math.NaN()
}

// analyse gives a row of the analysis of the lab for the readings of one run.
func analyse(r labRun) LabRow {
	T := r.Ten / 10
	row := LabRow{T: T, Droop: Droop(gravity, T, labEll) * 180 / math.Pi}
	row.R, row.UCirc = CircleSpeed(gravity, T, labEll)
	_, ue1 := CircleSpeed(gravity, T, labEll+labDEll)
	_, ue2 := CircleSpeed(gravity, T, labEll-labDEll)
	_, ut1 := CircleSpeed(gravity, T+labDTen/10, labEll)
	_, ut2 := CircleSpeed(gravity, T-labDTen/10, labEll)
	row.DUCirc = math.Hypot(math.Abs(ue1-ue2)/2, math.Abs(ut1-ut2)/2)
	row.FMax, row.SMax = MeanSE(r.Max)
	row.FMin, row.SMin = MeanSE(r.Min)
	row.UD, row.F = LabSpeed(labV, row.FMax, row.FMin)
	s := row.FMax + row.FMin
	row.DUD = math.Hypot(row.UD*labDV/labV, labV*math.Hypot(2*row.FMin*row.SMax, 2*row.FMax*row.SMin)/(s*s))
	return row
}

// run parses the flags in args, computes, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("doppler", flag.ContinueOnError)
	v := fs.Float64("v", 343, "the speed of sound for the car, m/s")
	horn := fs.Float64("horn", 400, "the frequency of the horn, Hz")
	car := fs.Float64("car", 30, "the speed of the car, m/s")
	wind := fs.Float64("wind", 15, "the speed of the wind, m/s")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *v <= 0 || *horn <= 0 || *car <= 0 || *car >= *v || *wind < 0 || *wind >= *v {
		return fmt.Errorf("need a positive speed of sound and horn, and a car and a wind slower than sound")
	}
	V, F, U := *v, *horn, *car
	head := fmt.Sprintf("# doppler -v %g -horn %g -car %g -wind %g\n", V, F, U, *wind)
	sum := Summary{V: V, Horn: F, Car: U}
	b := strings.Builder{}

	// A source and an observer on a line: the ratio f'/f against u/v, by crests and by the formula.
	b.WriteString(head + "u_over_v,source_crests,source_formula,observer_crests,observer_formula\n")
	for i := -18; i <= 18; i++ {
		q := float64(i) / 20
		s, o := onLine(1, 1, 0, q, 5), onLine(1, 1, q, 0, 5)
		se, oe := Doppler(1, 1, 0, q), Doppler(1, 1, q, 0)
		sum.LineErr = math.Max(sum.LineErr, math.Max(math.Abs(s/se-1), math.Abs(o/oe-1)))
		if i == 10 {
			sum.SourceHalf, sum.ObserverHalf = s, o
		}
		fmt.Fprintf(&b, "%g,%.12f,%.12f,%.12f,%.12f\n", q, s, se, o, oe)
	}
	if err := write(*out, "ratio.csv", b.String()); err != nil {
		return err
	}

	// The car of ex:wsp-car-horn, on a line through the listener, and a driver toward a parked car.
	sum.Approach = onLine(F, V, 0, U, 3)
	sum.Recede = onLine(F, V, 0, -U, 3)
	sum.Drop = sum.Approach - sum.Recede
	sum.DropRatio = sum.Approach / sum.Recede
	sum.Driver = onLine(F, V, U, 0, 3)
	for _, x := range []float64{sum.Approach / Doppler(F, V, 0, U), sum.Recede / Doppler(F, V, 0, -U),
		sum.Driver / Doppler(F, V, U, 0)} {
		sum.LineErr = math.Max(sum.LineErr, math.Abs(x-1))
	}

	// A wind from the source to the observer: in the frame of the air both move against the wind.
	ws := Straight(Vec{}, Vec{-*wind, 0})
	wo := Straight(Vec{100, 0}, Vec{-*wind, 0})
	_, _, wf := Heard(ws, wo, V, F, 0, 3)
	sum.Wind = wf[2]

	// A car that passes at the closest distance d; nearest at t = 0.
	b.Reset()
	b.WriteString(head + "d_m,t_s,emitted_s,f_crests_Hz,f_angle_Hz\n")
	const span = 4.0

	for _, d := range []float64{3, 10, 30} {
		src := Straight(Vec{}, Vec{U, 0})
		obs := Straight(Vec{0, d}, Vec{})
		count := int(2 * span * F)
		_, mid, fr := Heard(src, obs, V, F, -span, count)
		for n := range fr {
			te := -span + (float64(n)+0.5)/F
			fa := CarAngle(F, V, U, d, te)
			sum.AngleErr = math.Max(sum.AngleErr, math.Abs(fr[n]/fa-1))
			if n%4 == 0 {
				fmt.Fprintf(&b, "%g,%.6f,%.6f,%.6f,%.6f\n", d, mid[n], te, fr[n], fa)
			}
		}
		c := math.Sqrt(0.5)
		f45, f135 := F*V/(V-U*c), F*V/(V+U*c)
		sum.Distances = append(sum.Distances, d)
		sum.FallWidth = append(sum.FallWidth, cross(mid, fr, f135)-cross(mid, fr, f45))
	}
	if err := write(*out, "car.csv", b.String()); err != nil {
		return err
	}

	// The crests at one instant of a source at Mach 0.5 and Mach 2, with v = 1 and T = 1; the source is at x = 0.
	b.Reset()
	b.WriteString(head + "mach,crest,centre_x,radius\n")
	for _, m := range []float64{0.5, 2} {
		front := []float64{}
		back := []float64{}
		for n := 1; n <= 8; n++ {
			te := -float64(n)
			cx, rad := m*te, -te
			front = append(front, cx+rad)
			back = append(back, cx-rad)
			fmt.Fprintf(&b, "%g,%d,%g,%g\n", m, n, cx, rad)
		}
		if m == 0.5 {
			sum.FrontSpacing, sum.BackSpacing = front[1]-front[0], back[0]-back[1]
		}
	}
	if err := write(*out, "crests.csv", b.String()); err != nil {
		return err
	}
	sum.MachTwo = MachAngle(V, 2*V, 100, 10) * 180 / math.Pi
	sum.MachOnePtTwo = MachAngle(V, 1.2*V, 100, 10) * 180 / math.Pi

	// The lab: the analysis of the readings of the three runs.
	b.Reset()
	b.WriteString(head + "run,period_s,droop_deg,radius_m,u_circ,u_circ_unc,f_max,f_max_unc,f_min,f_min_unc,f_Hz," +
		"u_D,u_D_unc\n")
	for i, r := range labRuns {
		row := analyse(r)
		sum.Lab = append(sum.Lab, row)
		fmt.Fprintf(&b, "%d,%.2f,%.2f,%.4f,%.4f,%.4f,%.3f,%.3f,%.3f,%.3f,%.3f,%.4f,%.4f\n", i+1, row.T, row.Droop,
			row.R, row.UCirc, row.DUCirc, row.FMax, row.SMax, row.FMin, row.SMin, row.F, row.UD, row.DUD)
	}
	if err := write(*out, "lab.csv", b.String()); err != nil {
		return err
	}

	// Run 2 of the model, as phone B hears it, with the delay of the sound.
	r2, u2 := CircleSpeed(gravity, labT2, labEll)
	sum.TraceU = u2
	src := Circle(Vec{}, r2, 2*math.Pi/labT2, labPh)
	obs := Straight(Vec{labD, 0}, Vec{})
	_, mid, fr := Heard(src, obs, labV, labF, -0.05, int(math.Round(4.45*labF)))
	b.Reset()
	b.WriteString(head + "t_s,f_Hz\n")
	sum.TraceMin = math.Inf(1)
	for n := range fr {
		sum.TraceMax = math.Max(sum.TraceMax, fr[n])
		sum.TraceMin = math.Min(sum.TraceMin, fr[n])
		if n%40 == 0 && mid[n] >= 0 {
			fmt.Fprintf(&b, "%.5f,%.4f\n", mid[n], fr[n])
		}
	}
	sum.TraceMaxExact, sum.TraceMinExact = labF*labV/(labV-u2), labF*labV/(labV+u2)
	tmax, tmin := extremes(mid, fr, 0)
	if len(tmax) > 1 && len(tmin) > 0 {
		j := 0
		for j < len(tmin) && tmin[j] < tmax[0] {
			j++
		}
		if j < len(tmin) {
			sum.Fall = tmin[j] - tmax[0]
			k := 1
			for k < len(tmax) && tmax[k] < tmin[j] {
				k++
			}
			if k < len(tmax) {
				sum.Rise = tmax[k] - tmin[j]
			}
		}
	}
	if err := write(*out, "trace.csv", b.String()); err != nil {
		return err
	}

	// One phone: the phone that records moves on the circle, and a speaker at rest plays the tone.
	_, _, fo := Heard(Straight(Vec{labD, 0}, Vec{}), src, labV, labF, 0, int(math.Round(2*labT2*labF)))
	omax, omin := 0.0, math.Inf(1)
	for _, x := range fo {
		omax, omin = math.Max(omax, x), math.Min(omin, x)
	}
	sum.OnePhoneU, sum.OnePhoneF = LabSpeed(labV, omax, omin)
	sum.OnePhoneMean = (omax + omin) / 2

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "car: %.4f Hz before, %.4f Hz after, drop %.4f Hz, ratio %.4f; driver %.4f Hz\n", sum.Approach,
		sum.Recede, sum.Drop, sum.DropRatio, sum.Driver)
	fmt.Fprintf(w, "line: crests against the formula %.3e; half the speed of sound: source %.6f, observer %.6f\n",
		sum.LineErr, sum.SourceHalf, sum.ObserverHalf)
	fmt.Fprintf(w, "wind: %.9f Hz\n", sum.Wind)
	fmt.Fprintf(w, "pass: fall %v s for d = %v m, angle formula %.3e\n", sum.FallWidth, sum.Distances, sum.AngleErr)
	fmt.Fprintf(w, "Mach 0.5: spacing %.6f in front, %.6f behind; cone %.4f deg at Mach 2, %.4f deg at Mach 1.2\n",
		sum.FrontSpacing, sum.BackSpacing, sum.MachTwo, sum.MachOnePtTwo)
	for i, r := range sum.Lab {
		fmt.Fprintf(w, "lab run %d: T %.2f s, droop %.1f deg, r %.2f m, u_circ %.2f(%.2f), f_max %.1f(%.1f), "+
			"f_min %.1f(%.1f), f %.1f, u_D %.2f(%.2f) m/s\n", i+1, r.T, r.Droop, r.R, r.UCirc, r.DUCirc, r.FMax,
			r.SMax, r.FMin, r.SMin, r.F, r.UD, r.DUD)
	}
	fmt.Fprintf(w, "trace: u %.4f m/s, f_max %.4f (exact %.4f), f_min %.4f (exact %.4f), fall %.3f s, rise %.3f s\n",
		sum.TraceU, sum.TraceMax, sum.TraceMaxExact, sum.TraceMin, sum.TraceMinExact, sum.Fall, sum.Rise)
	fmt.Fprintf(w, "one phone: u_D %.4f m/s, f %.4f Hz, mean %.4f Hz\n", sum.OnePhoneU, sum.OnePhoneF,
		sum.OnePhoneMean)
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
