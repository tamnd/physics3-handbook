// Package model is the model of the simulation transit of A1, Chapter 13: the light curve of a dark planet that
// crosses a star darkened toward its limb, and the fit of that curve to a light curve of TESS.
//
// The star is a disk of radius 1 whose brightness falls from the centre to the limb by the linear law
//
//	I(mu)/I(1) = 1 - u (1 - mu),   mu = cos(theta) = sqrt(1 - r^2),
//
// with r the distance from the centre in units of the radius of the star. The planet is a dark disk of radius
// k = Rp/R* whose centre lies at the distance z from the centre of the star. The light that the planet hides is the
// integral of I over the part of the star it covers. The model takes it ring by ring: the ring of radius r loses the
// arc 2 r kappa(r) dr, where kappa is the half-angle of the arc inside the planet. The rule of the midpoint after the
// change of variable r = r1 + (r2 - r1)(1 - cos(phi))/2 puts more points near the ends, where kappa changes fast.
// With u = 0 the result is the exact area of the overlap of two circles. FluxQuad does the same for the quadratic
// law I(mu)/I(1) = 1 - u1 (1 - mu) - u2 (1 - mu)^2, used to test how much the law moves the fit.
//
// The planet moves on a circle of radius a = aR R* in the period P, seen at the impact parameter b = aR cos(i). At the
// time t from the middle of the transit, z = aR sqrt(sin^2(2 pi t/P) + cos^2(i) cos^2(2 pi t/P)).
package model

import (
	"encoding/csv"
	"errors"
	"fmt"
	"io"
	"math"
	"sort"
	"strconv"
	"strings"
)

// Steps is the number of rings of the integral over the covered part of the star.
const Steps = 200

// Overlap is the area of the part of a disk of radius 1 covered by a disk of radius k whose centre lies at the
// distance z, divided by pi: k^2 when the small disk lies inside, 0 when the disks do not touch, and the area of the
// lens between them in between. It is the depth of a transit in front of a disk of even brightness.
func Overlap(z, k float64) float64 {
	z = math.Abs(z)
	switch {
	case z >= 1+k:
		return 0
	case z <= k-1: // the planet covers the whole star
		return 1
	case z <= 1-k:
		return k * k
	}
	a := math.Acos(clamp((z*z + k*k - 1) / (2 * z * k)))
	c := math.Acos(clamp((z*z + 1 - k*k) / (2 * z)))
	s := math.Sqrt(math.Max(0, (-z+k+1)*(z+k-1)*(z-k+1)*(z+k+1)))
	return (k*k*a + c - s/2) / math.Pi
}

func clamp(x float64) float64 { return math.Max(-1, math.Min(1, x)) }

// Brightness is I(mu)/I(1) of the linear law at the distance r from the centre of the star (r <= 1).
func Brightness(r, u float64) float64 {
	return 1 - u*(1-math.Sqrt(math.Max(0, 1-r*r)))
}

// Flux is the light of the star, as a fraction of its light out of transit, when a dark disk of radius k lies at the
// distance z from its centre. The star is darkened by the linear law with the coefficient u, and the whole star
// gives pi (1 - u/3). The law is split as I = (1 - u) + u mu. The even part hides (1 - u) pi Overlap(z, k), exactly.
// Of the part u mu, the rings inside the planet (r < k - z) give (2 pi/3)(1 - (1 - r^2)^(3/2)) at once, and the
// rings that the edge of the planet crosses are summed with Steps points.
func Flux(z, k, u float64) float64 {
	z = math.Abs(z)
	if z >= 1+k {
		return 1
	}
	if z <= k-1 {
		return 0
	}
	hidden := (1 - u) * math.Pi * Overlap(z, k)
	if u != 0 {
		hidden += u * coveredMu(z, k)
	}
	return 1 - hidden/(math.Pi*(1-u/3))
}

// coveredMu is the integral of mu = sqrt(1 - r^2) over the part of the star covered by the disk of radius k at the
// distance z.
func coveredMu(z, k float64) float64 {
	sum := 0.0
	r1 := z - k
	if r1 < 0 { // the rings r < k - z lie inside the planet
		a := -r1
		sum = 2 * math.Pi / 3 * (1 - math.Pow(1-a*a, 1.5))
		r1 = a
	}
	return sum + edgeRings(z, k, r1, func(r float64) float64 { return math.Sqrt(math.Max(0, 1-r*r)) })
}

// edgeRings sums g(r) over the rings from r1 to min(1, z + k) that the edge of the planet crosses, each ring giving
// g(r) 2 r kappa(r) dr, with Steps points.
func edgeRings(z, k, r1 float64, g func(float64) float64) float64 {
	r2 := math.Min(1, z+k)
	if r2 <= r1 {
		return 0
	}
	L := r2 - r1
	sum := 0.0
	for j := 0; j < Steps; j++ {
		phi := math.Pi * (float64(j) + 0.5) / Steps
		r := r1 + L*(1-math.Cos(phi))/2
		dr := L * math.Sin(phi) * math.Pi / (2 * Steps)
		kappa := math.Acos(clamp((r*r + z*z - k*k) / (2 * r * z)))
		sum += g(r) * 2 * r * kappa * dr
	}
	return sum
}

// coveredR2 is the integral of r^2 over the part of the star covered by the disk of radius k at the distance z. The
// rings inside the planet give pi a^4/2.
func coveredR2(z, k float64) float64 {
	sum := 0.0
	r1 := z - k
	if r1 < 0 {
		a := math.Min(1, -r1)
		sum = math.Pi * a * a * a * a / 2
		r1 = a
	}
	return sum + edgeRings(z, k, r1, func(r float64) float64 { return r * r })
}

// FluxQuad is the flux of the star, in units of its whole light, for the quadratic law of limb darkening
// I(mu)/I(1) = 1 - u1 (1 - mu) - u2 (1 - mu)^2. With mu^2 = 1 - r^2 the law is split as
// I = (1 - u1 - 2 u2) + (u1 + 2 u2) mu + u2 r^2, and the whole star gives pi (1 - u1/3 - u2/6). With u2 = 0 it is
// Flux.
func FluxQuad(z, k, u1, u2 float64) float64 {
	z = math.Abs(z)
	if z >= 1+k {
		return 1
	}
	if z <= k-1 {
		return 0
	}
	hidden := (1-u1-2*u2)*math.Pi*Overlap(z, k) + (u1+2*u2)*coveredMu(z, k) + u2*coveredR2(z, k)
	return 1 - hidden/(math.Pi*(1-u1/3-u2/6))
}

// Params are the shape of a transit: the ratio of the radii k = Rp/R*, the impact parameter b, the radius of the
// orbit aR = a/R* and the coefficient u of the limb darkening.
type Params struct {
	K  float64 `json:"k"`
	B  float64 `json:"b"`
	AR float64 `json:"a_over_rstar"`
	U  float64 `json:"u"`
}

// Quad is the shape of a transit for the quadratic law: k, b, aR and the two coefficients u1 and u2.
type Quad struct {
	K  float64 `json:"k"`
	B  float64 `json:"b"`
	AR float64 `json:"a_over_rstar"`
	U1 float64 `json:"u1"`
	U2 float64 `json:"u2"`
}

// Z is the distance between the centres of the planet and the star, in units of the radius of the star, at the time
// t from the middle of the transit, for a circular orbit of period P.
func Z(t, P, aR, b float64) float64 {
	ph := 2 * math.Pi * t / P
	ci := b / aR
	s, c := math.Sin(ph), math.Cos(ph)
	if c < 0 { // the planet is behind the star
		return math.Inf(1)
	}
	return aR * math.Sqrt(s*s+ci*ci*c*c)
}

// Model is the flux at the time t from the middle of the transit, averaged over a window of width w around t with
// sub points; w = 0 or sub < 2 gives the flux at t.
func Model(t float64, p Params, P, w float64, sub int) float64 {
	if w <= 0 || sub < 2 {
		return Flux(Z(t, P, p.AR, p.B), p.K, p.U)
	}
	m := 0.0
	for i := 0; i < sub; i++ {
		dt := w * ((float64(i)+0.5)/float64(sub) - 0.5)
		m += Flux(Z(t+dt, P, p.AR, p.B), p.K, p.U)
	}
	return m / float64(sub)
}

// ModelQuad is Model for the quadratic law.
func ModelQuad(t float64, q Quad, P, w float64, sub int) float64 {
	if w <= 0 || sub < 2 {
		return FluxQuad(Z(t, P, q.AR, q.B), q.K, q.U1, q.U2)
	}
	m := 0.0
	for i := 0; i < sub; i++ {
		dt := w * ((float64(i)+0.5)/float64(sub) - 0.5)
		m += FluxQuad(Z(t+dt, P, q.AR, q.B), q.K, q.U1, q.U2)
	}
	return m / float64(sub)
}

// Duration is the time from the first to the fourth contact, when z = 1 + k: (P/pi) asin(sqrt((1 + k)^2 - b^2) /
// (aR sin i)). It is 0 when the planet misses the star.
func Duration(p Params, P float64) float64 {
	x := (1+p.K)*(1+p.K) - p.B*p.B
	if x <= 0 {
		return 0
	}
	si := math.Sqrt(1 - (p.B/p.AR)*(p.B/p.AR))
	return P / math.Pi * math.Asin(math.Min(1, math.Sqrt(x)/(p.AR*si)))
}

// StarDensity is the mean density of the star from aR and the period P in seconds, for a planet of small mass:
// 3 pi aR^3 / (G P^2), in kg/m^3.
func StarDensity(aR, P float64) float64 {
	return 3 * math.Pi * aR * aR * aR / (G * P * P)
}

// G is the constant of gravitation, N m^2/kg^2 (CODATA 2022).
const G = 6.67430e-11

// Obs is a time of a light curve with its flux and the error of the flux.
type Obs struct {
	T, F, E float64
}

// ReadCSV reads a light curve with the columns time_btjd, pdcsap_flux, pdcsap_flux_err and quality, as in
// data/A1/tess-hot-jupiter, and keeps the rows with the flag 0. Lines that start with # are comments.
func ReadCSV(r io.Reader) (good []Obs, rows int, err error) {
	cr := csv.NewReader(r)
	cr.Comment = '#'
	head, err := cr.Read()
	if err != nil {
		return nil, 0, err
	}
	col := map[string]int{}
	for i, h := range head {
		col[strings.TrimSpace(h)] = i
	}
	for _, need := range []string{"time_btjd", "pdcsap_flux", "pdcsap_flux_err", "quality"} {
		if _, ok := col[need]; !ok {
			return nil, 0, fmt.Errorf("no column %s", need)
		}
	}
	for {
		rec, err := cr.Read()
		if err == io.EOF {
			break
		}
		if err != nil {
			return nil, rows, err
		}
		rows++
		if strings.TrimSpace(rec[col["quality"]]) != "0" {
			continue
		}
		var v [3]float64
		for i, name := range []string{"time_btjd", "pdcsap_flux", "pdcsap_flux_err"} {
			if v[i], err = strconv.ParseFloat(strings.TrimSpace(rec[col[name]]), 64); err != nil {
				return nil, rows, fmt.Errorf("row %d: %w", rows, err)
			}
		}
		if !math.IsNaN(v[1]) {
			good = append(good, Obs{v[0], v[1], v[2]})
		}
	}
	if len(good) == 0 {
		return nil, rows, errors.New("no good rows")
	}
	return good, rows, nil
}

// Window is the part of a light curve around one transit, divided by a straight line fitted to the times outside
// the transit, and with the times counted from the middle Tc.
type Window struct {
	N   int     // the number of the transit, Tc = T0 + N P
	Tc  float64 // the predicted middle
	Obs []Obs   // T from Tc, F and E divided by the line
}

// Windows cuts the light curve into the windows of half-width half around the predicted middles T0 + n P. It fits a
// straight line to the times farther than out from the middle and divides by it. A window needs minOut times outside
// the transit and some inside it; else it is left out.
func Windows(obs []Obs, T0, P, half, out float64, minOut int) []Window {
	if len(obs) == 0 {
		return nil
	}
	n0 := int(math.Ceil((obs[0].T - half - T0) / P))
	n1 := int(math.Floor((obs[len(obs)-1].T + half - T0) / P))
	var ws []Window
	for n := n0; n <= n1; n++ {
		tc := T0 + float64(n)*P
		var in, oo []Obs
		for _, o := range obs {
			d := o.T - tc
			if math.Abs(d) < half {
				in = append(in, Obs{d, o.F, o.E})
				if math.Abs(d) > out {
					oo = append(oo, Obs{d, o.F, o.E})
				}
			}
		}
		if len(oo) < minOut || len(in)-len(oo) < minOut/4 {
			continue
		}
		a, b := Line(oo)
		for i := range in {
			l := a + b*in[i].T
			in[i].F /= l
			in[i].E /= l
		}
		ws = append(ws, Window{n, tc, in})
	}
	return ws
}

// Line is the straight line F = a + b T fitted by least squares to the points.
func Line(o []Obs) (a, b float64) {
	var mt, mf float64
	for _, p := range o {
		mt += p.T
		mf += p.F
	}
	n := float64(len(o))
	mt /= n
	mf /= n
	var sxy, sxx float64
	for _, p := range o {
		sxy += (p.T - mt) * (p.F - mf)
		sxx += (p.T - mt) * (p.T - mt)
	}
	if sxx == 0 {
		return mf, 0
	}
	b = sxy / sxx
	return mf - b*mt, b
}

// Bin is the mean of the folded points in a bin of time.
type Bin struct {
	T float64 // the middle of the bin, from the middle of the transit
	F float64 // the mean flux
	N int     // the number of points
}

// Fold puts the points of all the windows on one time axis and takes the mean in bins of width w centred on the
// multiples of w. Bins with fewer than minN points are left out.
func Fold(ws []Window, w float64, minN int) []Bin {
	sum := map[int]float64{}
	cnt := map[int]int{}
	for _, win := range ws {
		for _, o := range win.Obs {
			i := int(math.Round(o.T / w))
			sum[i] += o.F
			cnt[i]++
		}
	}
	var keys []int
	for i, c := range cnt {
		if c >= minN {
			keys = append(keys, i)
		}
	}
	sort.Ints(keys)
	bs := make([]Bin, len(keys))
	for j, i := range keys {
		bs[j] = Bin{float64(i) * w, sum[i] / float64(cnt[i]), cnt[i]}
	}
	return bs
}

// Scatter is the standard deviation of the bins farther than out from the middle: the noise of one bin.
func Scatter(bs []Bin, out float64) float64 {
	var v []float64
	for _, b := range bs {
		if math.Abs(b.T) > out {
			v = append(v, b.F)
		}
	}
	return stdev(v)
}

func stdev(v []float64) float64 {
	if len(v) < 2 {
		return math.NaN()
	}
	m := 0.0
	for _, x := range v {
		m += x
	}
	m /= float64(len(v))
	s := 0.0
	for _, x := range v {
		s += (x - m) * (x - m)
	}
	return math.Sqrt(s / float64(len(v)-1))
}

// Fitter fits the shape of a transit to the bins of a folded light curve, each with the error Sigma.
type Fitter struct {
	Bins  []Bin
	P     float64 // the period, days
	W     float64 // the width of a bin, days: the model is averaged over it
	Sub   int     // the sub points of the average
	Sigma float64 // the error of one bin
}

// Chi2 is the sum of ((F - model)/Sigma)^2 over the bins, or +Inf outside 0 < k < 0.5, 0 <= b < 1 + k, 1.5 < aR < 100
// and -0.5 <= u <= 1.5.
func (f Fitter) Chi2(p Params) float64 {
	if !(p.K > 0 && p.K < 0.5 && p.B >= 0 && p.B < 1+p.K && p.AR > 1.5 && p.AR < 100 && p.U >= -0.5 && p.U <= 1.5) {
		return math.Inf(1)
	}
	c := 0.0
	for _, b := range f.Bins {
		d := (b.F - Model(b.T, p, f.P, f.W, f.Sub)) / f.Sigma
		c += d * d
	}
	return c
}

// Fit finds the shape of least chi^2 from the start p0 by the simplex method of Nelder and Mead, started again
// from its best point until chi^2 stops falling. The parameters named in fixed ("k", "b", "aR", "u") keep their
// values from p0.
func (f Fitter) Fit(p0 Params, fixed ...string) (Params, float64) {
	v, c := fitFree([]float64{p0.K, p0.B, p0.AR, p0.U}, []float64{0.003, 0.05, 0.3, 0.05},
		[]string{"k", "b", "aR", "u"}, fixed, func(v []float64) float64 { return f.Chi2(Params{v[0], v[1], v[2], v[3]}) })
	return Params{v[0], v[1], v[2], v[3]}, c
}

// Chi2Quad is Chi2 for the quadratic law, or +Inf outside 0 < k < 0.5, 0 <= b < 1 + k, 1.5 < aR < 100,
// -1 <= u1 <= 2, -1 <= u2 <= 1.5 and u1 + u2 <= 1 (the limb not darker than black).
func (f Fitter) Chi2Quad(q Quad) float64 {
	if !(q.K > 0 && q.K < 0.5 && q.B >= 0 && q.B < 1+q.K && q.AR > 1.5 && q.AR < 100 && q.U1 >= -1 && q.U1 <= 2 &&
		q.U2 >= -1 && q.U2 <= 1.5 && q.U1+q.U2 <= 1) {
		return math.Inf(1)
	}
	c := 0.0
	for _, b := range f.Bins {
		d := (b.F - ModelQuad(b.T, q, f.P, f.W, f.Sub)) / f.Sigma
		c += d * d
	}
	return c
}

// FitQuad is Fit for the quadratic law; fixed may name "k", "b", "aR", "u1" and "u2".
func (f Fitter) FitQuad(q0 Quad, fixed ...string) (Quad, float64) {
	v, c := fitFree([]float64{q0.K, q0.B, q0.AR, q0.U1, q0.U2}, []float64{0.003, 0.05, 0.3, 0.05, 0.05},
		[]string{"k", "b", "aR", "u1", "u2"}, fixed,
		func(v []float64) float64 { return f.Chi2Quad(Quad{v[0], v[1], v[2], v[3], v[4]}) })
	return Quad{v[0], v[1], v[2], v[3], v[4]}, c
}

// fitFree minimises chi2 over the parameters v0 whose names are not in fixed, with the first steps of the simplex,
// by rounds of NelderMead that halve the steps, until a round gains less than 1e-6.
func fitFree(v0, steps []float64, names, fixed []string, chi2 func([]float64) float64) ([]float64, float64) {
	fix := map[string]bool{}
	for _, s := range fixed {
		fix[s] = true
	}
	var idx []int
	for i, n := range names {
		if !fix[n] {
			idx = append(idx, i)
		}
	}
	put := func(x []float64) []float64 {
		v := append([]float64(nil), v0...)
		for j, i := range idx {
			v[i] = x[j]
		}
		return v
	}
	x := make([]float64, len(idx))
	st := make([]float64, len(idx))
	for j, i := range idx {
		x[j], st[j] = v0[i], steps[i]
	}
	fn := func(x []float64) float64 { return chi2(put(x)) }
	best := fn(x)
	for round := 0; round < 8; round++ {
		y, c := NelderMead(fn, x, st, 1500, 1e-7)
		for j := range st {
			st[j] /= 2
		}
		done := best-c < 1e-6
		x, best = y, c
		if done && round > 0 {
			break
		}
	}
	return put(x), best
}

// NelderMead minimises fn from x0 with the first simplex of steps st. It stops after iter steps or when the values
// at the corners differ by less than tol.
func NelderMead(fn func([]float64) float64, x0, st []float64, iter int, tol float64) ([]float64, float64) {
	n := len(x0)
	if n == 0 {
		return x0, fn(x0)
	}
	S := make([][]float64, n+1)
	F := make([]float64, n+1)
	for i := range S {
		S[i] = append([]float64(nil), x0...)
		if i > 0 {
			S[i][i-1] += st[i-1]
		}
		F[i] = fn(S[i])
	}
	point := func(c, x []float64, t float64) []float64 {
		y := make([]float64, n)
		for j := range y {
			y[j] = c[j] + t*(x[j]-c[j])
		}
		return y
	}
	for it := 0; it < iter; it++ {
		order := make([]int, n+1)
		for i := range order {
			order[i] = i
		}
		sort.Slice(order, func(a, b int) bool { return F[order[a]] < F[order[b]] })
		S2, F2 := make([][]float64, n+1), make([]float64, n+1)
		for i, o := range order {
			S2[i], F2[i] = S[o], F[o]
		}
		S, F = S2, F2
		if F[n]-F[0] < tol {
			break
		}
		c := make([]float64, n)
		for i := 0; i < n; i++ {
			for j := range c {
				c[j] += S[i][j] / float64(n)
			}
		}
		xr := point(c, S[n], -1)
		fr := fn(xr)
		switch {
		case fr < F[0]:
			xe := point(c, S[n], -2)
			if fe := fn(xe); fe < fr {
				S[n], F[n] = xe, fe
			} else {
				S[n], F[n] = xr, fr
			}
		case fr < F[n-1]:
			S[n], F[n] = xr, fr
		default:
			xc := point(c, S[n], 0.5)
			if fc := fn(xc); fc < F[n] {
				S[n], F[n] = xc, fc
			} else {
				for i := 1; i <= n; i++ {
					S[i] = point(S[0], S[i], 0.5)
					F[i] = fn(S[i])
				}
			}
		}
	}
	b := 0
	for i := range F {
		if F[i] < F[b] {
			b = i
		}
	}
	return S[b], F[b]
}

// ProfilePoint is the least chi^2 at a fixed k, with the other three parameters fitted.
type ProfilePoint struct {
	Params
	Chi2 float64 `json:"chi2"`
}

// Profile fits b, aR and u at each fixed k. It starts from p0 and from the point found at the k before, so as not
// to stop in a side valley.
func (f Fitter) Profile(p0 Params, ks []float64) []ProfilePoint {
	out := make([]ProfilePoint, len(ks))
	prev := p0
	for i, k := range ks {
		var best ProfilePoint
		best.Chi2 = math.Inf(1)
		for _, s := range []Params{p0, prev} {
			s.K = k
			p, c := f.Fit(s, "k")
			if c < best.Chi2 {
				best = ProfilePoint{p, c}
			}
		}
		out[i], prev = best, best.Params
	}
	return out
}

// Curvature fits a parabola through three points of a profile, at k - h, k and k + h, and gives the change of k for
// which chi^2 grows by 1: h sqrt(2/(c(-) + c(+) - 2 c(0))).
func Curvature(cm, c0, cp, h float64) float64 {
	d := cm + cp - 2*c0
	if d <= 0 {
		return math.NaN()
	}
	return h * math.Sqrt(2/d)
}

// MidTime finds the shift s of the model p that fits the window best, by golden section between -span and +span,
// with the error of each point. It also gives the error of s, where chi^2 grows by 1.
func MidTime(w Window, p Params, P, span float64) (s, sig float64) {
	chi := func(s float64) float64 {
		c := 0.0
		for _, o := range w.Obs {
			d := (o.F - Model(o.T-s, p, P, 0, 0)) / o.E
			c += d * d
		}
		return c
	}
	g := (math.Sqrt(5) - 1) / 2
	a, b := -span, span
	x1, x2 := b-g*(b-a), a+g*(b-a)
	f1, f2 := chi(x1), chi(x2)
	for b-a > 1e-9 {
		if f1 < f2 {
			b, x2, f2 = x2, x1, f1
			x1 = b - g*(b-a)
			f1 = chi(x1)
		} else {
			a, x1, f1 = x1, x2, f2
			x2 = a + g*(b-a)
			f2 = chi(x2)
		}
	}
	s = (a + b) / 2
	h := 2e-4
	return s, Curvature(chi(s-h), chi(s), chi(s+h), h)
}

// Ephemeris is the straight line t_n = T0 + n P fitted by least squares to the middles of the transits, with the
// errors of T0 and P from the scatter of the points about the line, and the residuals.
type Ephemeris struct {
	T0, P, SigT0, SigP float64
	Resid              []float64 // t_n - (T0 + n P), days
}

// FitEphemeris fits the line to the numbers n and the times t of the transits (at least three).
func FitEphemeris(n []int, t []float64) (Ephemeris, error) {
	if len(n) != len(t) || len(n) < 3 {
		return Ephemeris{}, errors.New("need three transits or more")
	}
	o := make([]Obs, len(n))
	for i := range n {
		o[i] = Obs{T: float64(n[i]), F: t[i]}
	}
	a, b := Line(o)
	e := Ephemeris{T0: a, P: b}
	var mn, sxx, ss float64
	for _, x := range n {
		mn += float64(x)
	}
	mn /= float64(len(n))
	for i, x := range n {
		r := t[i] - (a + b*float64(x))
		e.Resid = append(e.Resid, r)
		ss += r * r
		sxx += (float64(x) - mn) * (float64(x) - mn)
	}
	s2 := ss / float64(len(n)-2)
	e.SigP = math.Sqrt(s2 / sxx)
	e.SigT0 = math.Sqrt(s2 * (1/float64(len(n)) + mn*mn/sxx))
	return e, nil
}
