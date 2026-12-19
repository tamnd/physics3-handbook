// Command foucault integrates the swing of a Foucault pendulum in the frame of the ground and writes the data for
// the figure m1-13-foucault-path of M1, Chapter 13:
//
//	go run ./M1/foucault -out M1/foucault/out
//
// It writes path.csv (a few swings with the rotation of the Earth made larger by -factor, so that the turn shows),
// turn.csv (the angle of the plane of the swing over -hours hours, with the true rotation) and summary.json.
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

// Sidereal is the rate of the rotation of the Earth, 2 pi / 86164.1 s, in rad/s.
const Sidereal = 2 * math.Pi / 86164.1

const deg = 180 / math.Pi

// Summary is the content of summary.json.
type Summary struct {
	Length   float64 `json:"length"`    // m
	G        float64 `json:"g"`         // m/s^2
	Amp      float64 `json:"amp"`       // m
	Lat      float64 `json:"lat"`       // degrees
	Omega    float64 `json:"omega"`     // rad/s
	Period   float64 `json:"period"`    // 2 pi sqrt(L/g), s
	Rate     float64 `json:"rate"`      // Omega sin(phi), degrees per hour
	Pole     float64 `json:"pole"`      // Omega, degrees per hour
	Factor   float64 `json:"factor"`    // the rotation of path.csv is factor times the true one
	Swings   int     `json:"swings"`    // the periods in path.csv
	Hours    float64 `json:"hours"`     // the span of turn.csv
	Steps    int     `json:"steps"`     // steps for each period
	SimRate  float64 `json:"sim_rate"`  // the rate from a fit of the turning points, degrees per hour
	MaxAngle float64 `json:"max_angle"` // the largest difference of the angle of the plane from Omega_z t, degrees
	MaxPath  float64 `json:"max_path"`  // the largest distance from the exact solution, over the amplitude
	MaxSpeed float64 `json:"max_speed"` // the largest speed at a turning point, over w0 A
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "foucault:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, integrates, writes the files and prints one line of result to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("foucault", flag.ContinueOnError)
	length := fs.Float64("length", 67, "the length of the pendulum, m (the Pantheon, Paris)")
	g := fs.Float64("g", 9.81, "the acceleration of free fall, m/s^2")
	amp := fs.Float64("amp", 3, "the amplitude of the swing, m")
	lat := fs.Float64("lat", 48.85, "the latitude, degrees (Paris)")
	factor := fs.Float64("factor", 200, "path.csv: make the rotation of the Earth this many times larger")
	swings := fs.Int("swings", 8, "path.csv: the number of periods")
	hours := fs.Float64("hours", 24, "turn.csv: the span, hours")
	every := fs.Float64("every", 0.25, "turn.csv: one row in this many hours")
	steps := fs.Int("steps", 200, "the steps for each period")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *length <= 0 || *g <= 0 || *amp <= 0 || *amp > 0.1**length || math.Abs(*lat) > 90 || *factor < 1 ||
		*swings < 1 || *hours <= 0 || *every <= 0 || *steps < 50 {
		return fmt.Errorf("need length, g > 0, 0 < amp <= length/10, |lat| <= 90, factor >= 1, swings >= 1, " +
			"hours > 0, every > 0 and steps >= 50")
	}
	w0 := math.Sqrt(*g / *length)
	T0 := 2 * math.Pi / w0
	wz := Sidereal * math.Sin(*lat/deg)
	h := T0 / float64(*steps)
	sum := Summary{Length: *length, G: *g, Amp: *amp, Lat: *lat, Omega: Sidereal, Period: T0, Rate: wz * deg * 3600,
		Pole: Sidereal * deg * 3600, Factor: *factor, Swings: *swings, Hours: *hours, Steps: *steps}

	// path.csv: a few swings with the rotation made larger
	fast := Pendulum{W0: w0, Wz: *factor * wz}
	var b strings.Builder
	head := fmt.Sprintf("# foucault -length %g -g %g -amp %g -lat %g -factor %g -swings %d -hours %g -every %g "+
		"-steps %d", *length, *g, *amp, *lat, *factor, *swings, *hours, *every, *steps)
	fmt.Fprintf(&b, "%s (x east, y north, in m; the rotation is %g times the true one)\nt,x,y\n", head, *factor)
	fastTurns, err1 := fast.Run(*amp, float64(*swings)*T0, h, func(t float64, s State) {
		fmt.Fprintf(&b, "%.4f,%.6f,%.6f\n", t, s.X, s.Y)
	})
	if err := write(*out, "path.csv", b.String()); err != nil {
		return err
	}

	// turn.csv: the true rotation over the hours
	p := Pendulum{W0: w0, Wz: wz}
	turns, err2 := p.Run(*amp, *hours*3600, h, nil)
	sum.MaxPath = math.Max(err1, err2)
	b.Reset()
	fmt.Fprintf(&b, "%s (the angle of the plane of the swing, clockwise from east, in degrees)\n"+
		"t_h,angle_deg,exact_deg\n", head)
	next := 0.0
	var st, sa, stt, sta float64 // the sums of the least-squares line of the angle against the time
	for _, tp := range turns {
		exact := wz * tp.T
		sum.MaxAngle = math.Max(sum.MaxAngle, math.Abs(tp.Angle-exact)*deg)
		sum.MaxSpeed = math.Max(sum.MaxSpeed, tp.Speed/(w0**amp))
		th := tp.T / 3600
		st, sa, stt, sta = st+th, sa+tp.Angle*deg, stt+th*th, sta+th*tp.Angle*deg
		if th >= next {
			fmt.Fprintf(&b, "%.6f,%.6f,%.6f\n", th, tp.Angle*deg, exact*deg)
			next += *every
		}
	}
	n := float64(len(turns))
	sum.SimRate = (n*sta - st*sa) / (n*stt - st*st)
	for _, tp := range fastTurns {
		sum.MaxSpeed = math.Max(sum.MaxSpeed, tp.Speed/(w0**amp))
	}
	if err := write(*out, "turn.csv", b.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}
	_, err = fmt.Fprintf(w, "period %.3f s; the plane turns %.4f degrees per hour (fit %.4f, pole %.4f); "+
		"angle to %.2e degrees, path to %.2e\n", T0, sum.Rate, sum.SimRate, sum.Pole, sum.MaxAngle, sum.MaxPath)
	return err
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
