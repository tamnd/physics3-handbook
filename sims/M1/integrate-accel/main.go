// Command integrate-accel integrates a record of an accelerometer twice by the trapezoid rule, to the velocity and the
// position, and shows what an offset, noise and the sample rate do to the result (M1, Chapter 1, sec:sensor-data).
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

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "integrate-accel:", err)
		os.Exit(1)
	}
}

// Summary is written to summary.json.
type Summary struct {
	G             float64   `json:"g"`
	Rate          float64   `json:"sample_rate_hz"`
	Offset        float64   `json:"lift_offset"`
	Noise         float64   `json:"noise"`
	Seed          uint64    `json:"seed"`
	DriftAt10     []float64 `json:"drift_at_10s_m"`
	DriftErr      float64   `json:"drift_largest_error_m"`
	TiltOffset    float64   `json:"tilt_offset"`
	TiltV10       float64   `json:"tilt_velocity_error_10s"`
	TiltX10       float64   `json:"tilt_position_error_10s_m"`
	TiltX60       float64   `json:"tilt_position_error_60s_m"`
	TiltNeeded    float64   `json:"offset_for_1cm_in_10s"`
	TiltNeededDeg float64   `json:"tilt_for_1cm_in_10s_deg"`
	Trapezoid3    float64   `json:"trapezoid_example"`
	Check4        float64   `json:"check_4"`
	Check3V       float64   `json:"check_3_velocity"`
	Check3X       float64   `json:"check_3_position_m"`
	ShakeErr      float64   `json:"shake_error_at_10s_m"`
	ShakeOffset   float64   `json:"shake_offset_error_at_10s_m"`
	ShakeOffsetV  float64   `json:"shake_offset_velocity_error_10s"`
	StepOrder     float64   `json:"step_order"`
	LiftClean     float64   `json:"lift_height_no_offset_m"`
	LiftCleanErr  float64   `json:"lift_largest_error_no_offset_m"`
	LiftRaw       float64   `json:"lift_height_offset_m"`
	LiftNoisy     float64   `json:"lift_height_offset_noise_m"`
	LiftRest      float64   `json:"lift_height_rest_mean_m"`
	LiftRestOff   float64   `json:"lift_rest_mean_offset"`
	LiftEnd       float64   `json:"lift_height_end_corrected_m"`
	LiftEndOff    float64   `json:"lift_end_offset"`
	LiftEndVRaw   float64   `json:"lift_v_end_before_correction"`
	ExrLiftTop    float64   `json:"exercise_lift_top_speed"`
	ExrLiftHeight float64   `json:"exercise_lift_height_m"`
	NoiseRMS10    float64   `json:"noise_rms_at_10s_m"`
	NoiseTheory10 float64   `json:"noise_rms_formula_at_10s_m"`
	Trials        int       `json:"noise_trials"`
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("integrate-accel", flag.ContinueOnError)
	fs.SetOutput(w)
	g := fs.Float64("g", 9.81, "free-fall acceleration, m/s^2")
	rate := fs.Float64("rate", 100, "sample rate of the lift record, Hz")
	offset := fs.Float64("offset", 0.02, "offset of the sensor in the lift record, m/s^2")
	noise := fs.Float64("noise", 0.05, "standard deviation of the noise of each sample, m/s^2")
	trials := fs.Int("trials", 2000, "records for the noise statistics")
	seed := fs.Uint64("seed", 1, "seed of the noise")
	out := fs.String("out", "out", "output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *g <= 0:
		return fmt.Errorf("-g must be positive, not %g", *g)
	case *rate < 5 || *rate > 5000:
		return fmt.Errorf("-rate must be from 5 to 5000 Hz, not %g", *rate)
	case math.Abs(*offset) > 1:
		return fmt.Errorf("-offset must be from -1 to 1 m/s^2, not %g", *offset)
	case *noise < 0 || *noise > 2:
		return fmt.Errorf("-noise must be from 0 to 2 m/s^2, not %g", *noise)
	case *trials < 10 || *trials > 100000:
		return fmt.Errorf("-trials must be from 10 to 100000, not %d", *trials)
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	cmd := "# integrate-accel " + strings.Join(args, " ")
	if len(args) == 0 {
		cmd = "# integrate-accel"
	}
	s := Summary{G: *g, Rate: *rate, Offset: *offset, Noise: *noise, Seed: *seed, Trials: *trials}
	var b strings.Builder

	// fig:offset-drift: a phone at rest whose sensor reads only the offset, 10 s at 400 Hz.
	offs := []float64{0.01, 0.05, 0.10}
	const dt4 = 1.0 / 400
	n10 := 4000
	var drift [][]float64
	for _, d := range offs {
		_, x := Twice(constant(d, n10+1), dt4, 0, 0)
		drift = append(drift, x)
		s.DriftAt10 = append(s.DriftAt10, x[n10])
		for k := range x {
			t := float64(k) * dt4
			s.DriftErr = math.Max(s.DriftErr, math.Abs(x[k]-0.5*d*t*t))
		}
	}
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "t,dx_001,dx_005,dx_010")
	for k := 0; k <= n10; k += 40 {
		fmt.Fprintf(&b, "%.2f,%.6f,%.6f,%.6f\n", float64(k)*dt4, drift[0][k], drift[1][k], drift[2][k])
	}
	if err := write(*out, "drift.csv", b.String()); err != nil {
		return err
	}

	// ex:drift-ten-seconds: a table tilted by 0.3 degrees.
	s.TiltOffset = *g * math.Sin(0.3*math.Pi/180)
	v, x := Twice(constant(s.TiltOffset, 24001), dt4, 0, 0)
	s.TiltV10, s.TiltX10, s.TiltX60 = v[n10], x[n10], x[24000]
	s.TiltNeeded = 2 * 0.01 / 100
	s.TiltNeededDeg = s.TiltNeeded / *g * 180 / math.Pi

	// The small sums of the text: three samples 0, 2.0, 3.0 at 0.25 s, and chk:sensor-data 3 and 4.
	s.Trapezoid3 = Trapezoid([]float64{0, 2, 3}, 0.25, 0)[2]
	s.Check4 = Trapezoid([]float64{0, 1, 2}, 0.5, 0)[2]
	v, x = Twice(constant(0.02, 3001), 0.01, 0, 0)
	s.Check3V, s.Check3X = v[3000], x[3000]

	// exr:trapezoid-program: a(t) = 2 cos(2 pi t) at 50 Hz for 10 s, with and without an offset of 0.01 m/s^2.
	shake := func(t float64) float64 { return 2 * math.Cos(2*math.Pi*t) }
	shakeX := func(t float64) float64 { return 2 / (4 * math.Pi * math.Pi) * (1 - math.Cos(2*math.Pi*t)) }
	_, a := Sample(shake, 0.02, 500)
	_, x = Twice(a, 0.02, 0, 0)
	s.ShakeErr = x[500] - shakeX(10)
	v, x2 := Twice(Sensor(a, 0.01, 0, nil), 0.02, 0, 0)
	s.ShakeOffset, s.ShakeOffsetV = x2[500]-x[500], v[500]-Trapezoid(a, 0.02, 0)[500]

	// The error against the step, for the shake over 10 s: the largest position error and the error at the end.
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "rate_hz,dt_s,max_x_error_m,max_v_error,x_error_at_10s_m")
	rates := []float64{10, 20, 25, 50, 100, 200, 400, 1000}
	var errs []float64
	for _, r := range rates {
		n := int(math.Round(10 * r))
		t, a := Sample(shake, 1/r, n)
		v, x := Twice(a, 1/r, 0, 0)
		ex, ev := 0.0, 0.0
		for k := range t {
			ex = math.Max(ex, math.Abs(x[k]-shakeX(t[k])))
			ev = math.Max(ev, math.Abs(v[k]-math.Sin(2*math.Pi*t[k])/math.Pi))
		}
		errs = append(errs, ex)
		fmt.Fprintf(&b, "%g,%.5f,%.6e,%.6e,%.6e\n", r, 1/r, ex, ev, x[n]-shakeX(10))
	}
	s.StepOrder = math.Log(errs[4]/errs[7]) / math.Log(10)
	if err := write(*out, "step.csv", b.String()); err != nil {
		return err
	}

	// fig:lift-height-two-ways: the ride, recorded at the rate with the offset, and with the offset and the noise.
	rng := rand.New(rand.NewPCG(*seed, 0x6c696674))
	dt := 1 / *rate
	n := int(math.Round(25 * *rate))
	var lift Lift
	t, a := Sample(lift.A, dt, n)
	_, yc := Twice(a, dt, 0, 0)
	for k := range t {
		s.LiftCleanErr = math.Max(s.LiftCleanErr, math.Abs(yc[k]-lift.Y(t[k])))
	}
	s.LiftClean = yc[n]
	rec := Sensor(a, *offset, 0, nil)
	_, yr := Twice(rec, dt, 0, 0)
	s.LiftRaw = yr[n]
	noisy := Sensor(a, *offset, *noise, rng)
	vn, yn := Twice(noisy, dt, 0, 0)
	s.LiftNoisy, s.LiftEndVRaw = yn[n], vn[n]
	s.LiftRestOff = RestOffset(noisy, dt, 2)
	_, yrest := Twice(Sensor(noisy, -s.LiftRestOff, 0, nil), dt, 0, 0)
	s.LiftRest = yrest[n]
	ve, off := EndCorrect(vn, dt)
	ye := Trapezoid(ve, dt, 0)
	s.LiftEnd, s.LiftEndOff = ye[n], off
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "t,a_true,a_record,a_noisy,y_true,y_offset,y_noisy,y_rest_mean,y_end_corrected")
	every := int(math.Max(1, math.Round(*rate/20)))
	for k := 0; k <= n; k += every {
		fmt.Fprintf(&b, "%.3f,%.3f,%.4f,%.4f,%.5f,%.5f,%.5f,%.5f,%.5f\n", t[k], a[k], rec[k], noisy[k], lift.Y(t[k]),
			yr[k], yn[k], yrest[k], ye[k])
	}
	if err := write(*out, "lift.csv", b.String()); err != nil {
		return err
	}

	// exr:lift-record: up at 0.80 m/s^2 for 2.5 s, 10 s at the top speed, down at 0.80 m/s^2 for 2.5 s.
	ride := func(t float64) float64 {
		switch {
		case t >= 1 && t < 3.5:
			return 0.8
		case t >= 13.5 && t < 16:
			return -0.8
		}
		return 0
	}
	_, a = Sample(ride, 0.01, 1700)
	v, x = Twice(a, 0.01, 0, 0)
	for _, u := range v {
		s.ExrLiftTop = math.Max(s.ExrLiftTop, u)
	}
	s.ExrLiftHeight = x[1700]

	// The noise alone: records of white noise at 400 Hz, integrated twice; the root-mean-square position against time.
	b.Reset()
	fmt.Fprintln(&b, cmd)
	fmt.Fprintln(&b, "t,rms_x_m,formula_m,rms_v,formula_v")
	sumx, sumv := make([]float64, n10+1), make([]float64, n10+1)
	zero := make([]float64, n10+1)
	sigma := *noise
	if sigma == 0 {
		sigma = 0.05
	}
	for range *trials {
		v, x := Twice(Sensor(zero, 0, sigma, rng), dt4, 0, 0)
		for k := range x {
			sumx[k] += x[k] * x[k]
			sumv[k] += v[k] * v[k]
		}
	}
	for k := 0; k <= n10; k += 40 {
		tk := float64(k) * dt4
		fmt.Fprintf(&b, "%.2f,%.6f,%.6f,%.6f,%.6f\n", tk, math.Sqrt(sumx[k]/float64(*trials)), NoiseRMS(sigma, dt4, tk),
			math.Sqrt(sumv[k]/float64(*trials)), sigma*math.Sqrt(dt4*tk))
	}
	s.NoiseRMS10, s.NoiseTheory10 = math.Sqrt(sumx[n10]/float64(*trials)), NoiseRMS(sigma, dt4, 10)
	if err := write(*out, "noise.csv", b.String()); err != nil {
		return err
	}

	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	fmt.Fprintf(w, "drift at 10 s: %.4f %.4f %.4f m; tilt 0.3 deg: %.4f m/s^2, %.3f m/s, %.3f m, %.1f m after 60 s\n",
		s.DriftAt10[0], s.DriftAt10[1], s.DriftAt10[2], s.TiltOffset, s.TiltV10, s.TiltX10, s.TiltX60)
	fmt.Fprintf(w, "shake: error %.1e m, with offset %.4f m; order %.3f\n", s.ShakeErr, s.ShakeOffset, s.StepOrder)
	fmt.Fprintf(w, "lift: clean %.5f m, offset %.3f m, noisy %.3f m, rest mean %.3f m (offset %.5f), end corrected %.3f m (offset %.5f)\n",
		s.LiftClean, s.LiftRaw, s.LiftNoisy, s.LiftRest, s.LiftRestOff, s.LiftEnd, s.LiftEndOff)
	fmt.Fprintf(w, "noise %.2f m/s^2 at 400 Hz: rms %.4f m after 10 s, formula %.4f m\n", sigma, s.NoiseRMS10, s.NoiseTheory10)
	return nil
}

func constant(c float64, n int) []float64 {
	a := make([]float64, n)
	for k := range a {
		a[k] = c
	}
	return a
}

func write(dir, name, text string) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
