// Command doppler computes the Doppler factor and the aberration of light from a source that moves at any speed, at
// every angle, and writes the data of R1, Chapter 10:
//
//	go run ./R1/doppler -out R1/doppler/out
//
// It writes angles.csv (for each angle in the frame of the receiver: the angle in the frame of the source, the
// Doppler factor, its series to second order and the apparent speed of a jet at that angle), speeds.csv (the factors
// forward, backward and at right angles, the angle with no shift, the headlight cone and the largest apparent speed,
// against the speed) and summary.json.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strings"

	"github.com/tamnd/physics3-handbook/sims/R1/doppler/model"
)

// Summary is the content of summary.json, at the chosen speed and angle.
type Summary struct {
	Beta        float64 `json:"beta"`
	Gamma       float64 `json:"gamma"`
	Frame       string  `json:"frame_of_the_angle"`
	Angle       float64 `json:"angle_deg"`
	Receiver    float64 `json:"angle_in_the_frame_of_the_receiver_deg"`
	Source      float64 `json:"angle_in_the_frame_of_the_source_deg"`
	Factor      float64 `json:"doppler_factor"`
	Forward     float64 `json:"factor_forward"`
	Backward    float64 `json:"factor_backward"`
	Transverse  float64 `json:"factor_at_90_deg_in_the_frame_of_the_receiver"`
	TransSource float64 `json:"factor_at_90_deg_in_the_frame_of_the_source"`
	NoShift     float64 `json:"angle_with_no_shift_deg"`
	Headlight   float64 `json:"headlight_half_angle_deg"`
	IvesMean    float64 `json:"mean_of_forward_and_backward_wavelengths_over_lambda0"`
	Apparent    float64 `json:"apparent_speed_of_a_jet_at_the_angle"`
	MostApp     float64 `json:"largest_apparent_speed"`
	MostAppAt   float64 `json:"angle_of_the_largest_apparent_speed_deg"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "doppler:", err)
		os.Exit(1)
	}
}

func rad(d float64) float64 { return d * math.Pi / 180 }
func deg(r float64) float64 { return r * 180 / math.Pi }

// run parses the flags in args, computes the factors, prints the result to w and writes the files.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("doppler", flag.ContinueOnError)
	beta := fs.Float64("beta", 0.6, "the speed of the source over c, from 0 to below 1")
	angle := fs.Float64("theta", 90, "the angle of the light from the motion of the source, in degrees from 0 to 180")
	frame := fs.String("frame", "receiver", "the frame in which the angle is measured: receiver or source")
	out := fs.String("out", "", "the folder for the output; with none, the program only prints the result")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case !(*beta >= 0 && *beta < 1):
		return errors.New("need a speed beta from 0 to below 1")
	case !(*angle >= 0 && *angle <= 180):
		return errors.New("need an angle from 0 to 180 degrees")
	case *frame != "receiver" && *frame != "source":
		return errors.New("need the frame receiver or source")
	}
	b := *beta
	th := rad(*angle)
	ts := model.Unaberrate(b, th)
	if *frame == "source" {
		ts, th = th, model.Aberrate(b, th)
	}
	most, mostAt := model.MostApparent(b)
	s := Summary{Beta: b, Gamma: model.Gamma(b), Frame: *frame, Angle: *angle, Receiver: deg(th), Source: deg(ts),
		Factor: model.Factor(b, th), Forward: model.Factor(b, 0), Backward: model.Factor(b, math.Pi),
		Transverse: model.Factor(b, math.Pi/2), TransSource: model.FactorSource(b, math.Pi/2),
		NoShift: deg(model.NoShift(b)), Headlight: deg(model.Headlight(b)), IvesMean: model.IvesMean(b),
		Apparent: model.Apparent(b, th), MostApp: most, MostAppAt: deg(mostAt)}
	fmt.Fprintf(w, "beta %g, gamma %.6f: at %.4g degrees in the frame of the receiver (%.4g in that of the source) f/f0 = %.6f\n",
		b, s.Gamma, s.Receiver, s.Source, s.Factor)
	fmt.Fprintf(w, "forward %.6f, backward %.6f, at 90 degrees %.6f (receiver) and %.6f (source); no shift at %.4g degrees, headlight cone %.4g degrees\n",
		s.Forward, s.Backward, s.Transverse, s.TransSource, s.NoShift, s.Headlight)
	if *out == "" {
		return nil
	}

	head := fmt.Sprintf("# doppler -beta %g -theta %g -frame %s\n", b, *angle, *frame)
	var a, v strings.Builder
	a.WriteString(head + "theta_deg,theta_source_deg,factor,factor_series2,apparent_speed\n")
	for d := 0; d <= 180; d++ {
		x := rad(float64(d))
		c := math.Cos(x)
		fmt.Fprintf(&a, "%d,%.4f,%.6f,%.6f,%.6f\n", d, deg(model.Unaberrate(b, x)), model.Factor(b, x),
			1+b*c+b*b*(c*c-0.5), model.Apparent(b, x))
	}
	v.WriteString(head + "beta,gamma,forward,backward,transverse,no_shift_deg,headlight_deg,largest_apparent_speed\n")
	for i := 0; i <= 99; i++ {
		x := float64(i) / 100
		m, _ := model.MostApparent(x)
		fmt.Fprintf(&v, "%.2f,%.6f,%.6f,%.6f,%.6f,%.4f,%.4f,%.6f\n", x, model.Gamma(x), model.Factor(x, 0),
			model.Factor(x, math.Pi), model.Factor(x, math.Pi/2), deg(model.NoShift(x)), deg(model.Headlight(x)), m)
	}
	js, err := json.MarshalIndent(s, "", "  ")
	if err != nil {
		return err
	}
	for _, f := range [][2]string{{"angles.csv", a.String()}, {"speeds.csv", v.String()}, {"summary.json", string(js) + "\n"}} {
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
