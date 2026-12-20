// Command packet moves a Gaussian wave packet through four media with different dispersion relations and writes the
// data for M2, Chapter 10 (dispersion):
//
//	go run ./M2/packet -out M2/packet/out
//
// The packet is u = e^{-x^2/(2 sigma^2)} e^{i k0 x} at t = 0 on a periodic grid. Each Fourier component moves as
// e^{i (k x - omega(k) t)}, so the motion is exact to round-off for any omega(k); the program takes the transform,
// turns the phase of each component and transforms back (a radix-2 FFT in plain Go). The units are k0 = 1 and
// omega(k0) = 1: the wavelength and the period of the carrier are 2 pi, and the phase velocity at k0 is 1 in each
// medium. The displacement is Re u and the envelope is |u|. The files are dispersion.csv, snapshots.csv, track.csv
// and summary.json.
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"math/cmplx"
	"os"
	"path/filepath"
	"strings"
)

// Result is one medium in summary.json.
type Result struct {
	Name       string  `json:"medium"`
	Phase      float64 `json:"phase_velocity"`      // omega(k0)/k0, 1
	Group      float64 `json:"group_velocity"`      // d omega/dk at k0
	GroupMean  float64 `json:"group_velocity_mean"` // <v_g> over the spectrum of the packet
	Curvature  float64 `json:"curvature"`           // d^2 omega/dk^2 at k0
	MeanSpeed  float64 `json:"centre_speed"`        // (<x>(T) - <x>(0))/T
	PeakSpeed  float64 `json:"peak_speed"`          // of the largest |u|
	CrestSpeed float64 `json:"crest_speed"`         // of the crest at the peak, the mean over the track
	Width0     float64 `json:"width_0"`             // the rms width of |u|^2 at t = 0, sigma/sqrt(2)
	Width      float64 `json:"width_end"`           // at t = T
	WidthExact float64 `json:"width_exact"`         // sqrt(width0^2 + T^2 Var(v_g))
	WidthGauss float64 `json:"width_quadratic"`     // the Gaussian formula with the curvature at k0
	MeanErr    float64 `json:"centre_error"`        // the largest |<x> - exact| over the track
	WidthErr   float64 `json:"width_error"`
}

// Summary is the content of summary.json.
type Summary struct {
	Sigma   float64  `json:"sigma"`
	K0      float64  `json:"k0"`
	T       float64  `json:"t_end"`
	N       int      `json:"points"`
	DX      float64  `json:"dx"`
	Results []Result `json:"media"`
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "packet:", err)
		os.Exit(1)
	}
}

// run parses the flags in args, moves the packets, writes the files and prints the results to w.
func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("packet", flag.ContinueOnError)
	sigma := fs.Float64("sigma", 10, "the width sigma of the Gaussian, in units of 1/k0")
	tend := fs.Float64("t", 200, "the time of the last frame, in units of 1/omega(k0)")
	frames := fs.Int("frames", 4, "the intervals between the snapshots")
	n := fs.Int("n", 4096, "the grid points, a power of 2")
	dx := fs.Float64("dx", 0.25, "the grid step")
	out := fs.String("out", "out", "the folder for the output")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *sigma <= 0 || *tend <= 0 || *frames < 1 || *n < 64 || *n&(*n-1) != 0 || *dx <= 0 || *dx > 1 {
		return fmt.Errorf("need positive sigma and t, frames >= 1, n a power of 2 from 64, and dx in (0, 1]")
	}
	g := Grid{X0: -float64(*n) * *dx / 4, DX: *dx, N: *n}
	if 1.6**tend+8**sigma > g.X(*n-1) || 8**sigma > -g.X0 {
		return fmt.Errorf("the grid from %g to %g is too short for sigma %g and t %g", g.X0, g.X(*n-1), *sigma, *tend)
	}
	head := fmt.Sprintf("# packet -sigma %g -t %g -frames %d -n %d -dx %g\n", *sigma, *tend, *frames, *n, *dx)
	const k0 = 1.0
	p := NewPacket(g, 0, *sigma, k0)
	media := Media()
	sum := Summary{Sigma: *sigma, K0: k0, T: *tend, N: *n, DX: *dx}

	var b strings.Builder
	b.WriteString(head + "medium,k,omega,phase_velocity,group_velocity\n")
	for _, md := range media {
		for i := 1; i <= 100; i++ {
			k := 0.02 * float64(i)
			fmt.Fprintf(&b, "%s,%.2f,%.9f,%.9f,%.9f\n", md.Name, k, md.Omega(k), md.Omega(k)/k, md.Group(k))
		}
	}
	if err := write(*out, "dispersion.csv", b.String()); err != nil {
		return err
	}

	var snap, track strings.Builder
	snap.WriteString(head + "medium,t,x,displacement,envelope\n")
	track.WriteString(head + "medium,t,centre,centre_exact,width,width_exact,width_quadratic,peak,crest_speed\n")
	const dt, dc = 2.0, 0.25 // the step of the track, and the short time over which a crest is followed
	nt := int(math.Round(*tend / dt))
	if nt < *frames {
		return fmt.Errorf("t %g is too short for %d frames with a track step of %g", *tend, *frames, dt)
	}
	for _, md := range media {
		r := Result{Name: md.Name, Phase: md.Omega(k0) / k0, Group: md.Group(k0), Curvature: md.Curve(k0)}
		u0 := p.At(md, 0)
		m0, w0 := Moments(g, u0)
		r.Width0 = w0
		pk0 := Peak(g, u0)
		var crest float64
		for i := 0; i <= nt; i++ {
			t := *tend * float64(i) / float64(nt)
			u := p.At(md, t)
			m, wd := Moments(g, u)
			me, we := p.Predict(md, m0, w0, t)
			wq := Gaussian(*sigma, r.Curvature, t)
			r.MeanErr = math.Max(r.MeanErr, math.Abs(m-me))
			r.WidthErr = math.Max(r.WidthErr, math.Abs(wd-we))
			pk := Peak(g, u)
			xc := Crest(g, u, pk, k0)
			v := (Crest(g, p.At(md, t+dc), xc+r.Phase*dc, k0) - xc) / dc
			crest += v / float64(nt+1)
			fmt.Fprintf(&track, "%s,%.3f,%.9f,%.9f,%.9f,%.9f,%.9f,%.6f,%.6f\n", md.Name, t, m, me, wd, we, wq, pk, v)
			if i == nt {
				r.MeanSpeed, r.PeakSpeed = (m-m0)/t, (pk-pk0)/t
				r.Width, r.WidthExact, r.WidthGauss = wd, we, wq
				r.GroupMean = (me - m0) / t
			}
			if i%(nt / *frames) == 0 {
				for j := range g.N {
					x := g.X(j)
					if j%2 == 0 && math.Abs(x-m) <= 5*wd {
						fmt.Fprintf(&snap, "%s,%.3f,%.3f,%.9f,%.9f\n", md.Name, t, x, real(u[j]), cmplx.Abs(u[j]))
					}
				}
			}
		}
		r.CrestSpeed = crest
		sum.Results = append(sum.Results, r)
	}
	if err := write(*out, "snapshots.csv", snap.String()); err != nil {
		return err
	}
	if err := write(*out, "track.csv", track.String()); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	if err := write(*out, "summary.json", string(js)+"\n"); err != nil {
		return err
	}

	fmt.Fprintf(w, "packet: sigma = %g, k0 = 1, omega(k0) = 1, t = 0 to %g, %d points with dx = %g\n", *sigma, *tend, *n, *dx)
	for _, r := range sum.Results {
		fmt.Fprintf(w, "%s: v_p %.4f, v_g %.6f (<v_g> %.6f), centre speed %.6f, peak speed %.6f, crest speed %.4f; "+
			"width %.4f to %.4f (exact %.4f, quadratic %.4f), errors centre %.1e, width %.1e\n", r.Name, r.Phase,
			r.Group, r.GroupMean, r.MeanSpeed, r.PeakSpeed, r.CrestSpeed, r.Width0, r.Width, r.WidthExact, r.WidthGauss,
			r.MeanErr, r.WidthErr)
	}
	return nil
}

func write(dir, name, text string) error {
	if err := os.MkdirAll(dir, 0o755); err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(dir, name), []byte(text), 0o644)
}
