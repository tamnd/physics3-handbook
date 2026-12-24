// Package model is the model of the simulation hubblefit of A1, Chapter 11: the fit of the Hubble law v = H d,
// a straight line through the origin, to the velocities v and the distances d of galaxies.
//
// The plain fit gives every galaxy the same weight. It makes the sum of the squared residuals (v - H d)^2 least,
// so
//
//	H = sum(d v) / sum(d^2),
//
// and takes the uncertainty of H from the scatter s of the residuals, s / sqrt(sum(d^2)) with s^2 = sum(r^2)/(n-1).
//
// The weighted fit gives each galaxy the weight w = 1/sigma^2, with the effective variance
//
//	sigma^2 = sigma_v^2 + pec^2 + (H sigma_d)^2,
//
// so the error of the distance counts as an error of the velocity at the slope H, and pec is the spread of the
// peculiar velocities of galaxies about the Hubble flow. Then H = sum(w d v) / sum(w d^2), with the uncertainty
// 1/sqrt(sum(w d^2)). Since sigma depends on H, the fit repeats until H no longer changes.
//
// The time back to d = 0 at a constant speed is d/v = 1/H, the Hubble time.
package model

import (
	"encoding/csv"
	"errors"
	"fmt"
	"io"
	"math"
	"math/rand"
	"strconv"
	"strings"
)

// Constants of the units: the parsec of the IAU (2015 Resolution B2), the Julian year, the speed of light.
const (
	MpcKm  = 3.0856775814913673e19 // kilometres in a megaparsec
	GyrSec = 3.15576e16            // seconds in a billion Julian years
	C      = 299792.458            // km/s
)

// Point is a galaxy: its distance and the error of the distance (Mpc), its velocity and the error of the velocity
// (km/s). An error that the data do not give is 0.
type Point struct {
	Name string
	D    float64
	SigD float64
	V    float64
	SigV float64
}

// Fit is the result of a fit of v = H d.
type Fit struct {
	Method     string  `json:"method"`          // "plain" or "weighted"
	N          int     `json:"n"`               // the galaxies
	H          float64 `json:"h"`               // the slope, km/s per Mpc
	SigH       float64 `json:"sigma_h"`         // its uncertainty from the errors (weighted) or the scatter (plain)
	SigHScat   float64 `json:"sigma_h_scatter"` // its uncertainty from the scatter of the residuals
	Chi2       float64 `json:"chi2"`            // sum of (r/sigma)^2; for the plain fit, n - 1
	DOF        int     `json:"dof"`             // n - 1
	RMS        float64 `json:"rms_kms"`         // the root mean square of the residuals, km/s
	Pec        float64 `json:"pec_kms"`         // the spread of peculiar velocities in the weights, km/s
	Q0         float64 `json:"q0"`              // the deceleration parameter of the correction to the velocity
	Corrected  bool    `json:"corrected"`       // whether the velocities carry that correction
	Iterations int     `json:"iterations"`
	HubbleTime float64 `json:"hubble_time_gyr"` // 1/H in billions of years
}

// HubbleTime is 1/H in billions of years for H in km/s per Mpc. For H = 70 it is 13.97 Gyr.
func HubbleTime(h float64) float64 {
	return MpcKm / h / GyrSec
}

func check(pts []Point) error {
	if len(pts) < 2 {
		return fmt.Errorf("%d points: a fit needs at least 2", len(pts))
	}
	for _, p := range pts {
		if !(p.D > 0) || math.IsNaN(p.V) || math.IsInf(p.V, 0) || p.SigD < 0 || p.SigV < 0 {
			return fmt.Errorf("point %q: d %g +- %g, v %g +- %g", p.Name, p.D, p.SigD, p.V, p.SigV)
		}
	}
	return nil
}

// Plain is the fit with equal weights.
func Plain(pts []Point) (Fit, error) {
	if err := check(pts); err != nil {
		return Fit{}, err
	}
	var sdv, sdd float64
	for _, p := range pts {
		sdv += p.D * p.V
		sdd += p.D * p.D
	}
	h := sdv / sdd
	var rr float64
	for _, p := range pts {
		r := p.V - h*p.D
		rr += r * r
	}
	n := len(pts)
	s := math.Sqrt(rr / float64(n-1))
	f := Fit{Method: "plain", N: n, H: h, SigH: s / math.Sqrt(sdd), DOF: n - 1, Chi2: float64(n - 1),
		RMS: math.Sqrt(rr / float64(n)), Iterations: 1, HubbleTime: HubbleTime(h)}
	f.SigHScat = f.SigH
	return f, nil
}

// Sigma is the effective error of the velocity of p at the slope h.
func Sigma(p Point, h, pec float64) float64 {
	return math.Sqrt(p.SigV*p.SigV + pec*pec + h*h*p.SigD*p.SigD)
}

// Weighted is the fit with the weights 1/sigma^2 of the effective variance, with the spread pec (km/s) of the
// peculiar velocities. It starts from the plain fit and stops when H changes by less than 1e-12 of itself.
func Weighted(pts []Point, pec float64) (Fit, error) {
	if err := check(pts); err != nil {
		return Fit{}, err
	}
	if pec < 0 {
		return Fit{}, fmt.Errorf("pec %g is negative", pec)
	}
	start, _ := Plain(pts)
	h := start.H
	var sw float64
	it := 0
	for it = 1; it <= 200; it++ {
		var swdv, swdd float64
		for _, p := range pts {
			s := Sigma(p, h, pec)
			if s == 0 {
				return Fit{}, fmt.Errorf("point %q has no error and pec is 0", p.Name)
			}
			w := 1 / (s * s)
			swdv += w * p.D * p.V
			swdd += w * p.D * p.D
		}
		hn := swdv / swdd
		sw = swdd
		done := math.Abs(hn-h) <= 1e-12*math.Abs(h)
		h = hn
		if done {
			break
		}
	}
	if it > 200 {
		return Fit{}, errors.New("the weighted fit does not converge")
	}
	var chi2, rr float64
	for _, p := range pts {
		r := p.V - h*p.D
		s := Sigma(p, h, pec)
		chi2 += r * r / (s * s)
		rr += r * r
	}
	n := len(pts)
	f := Fit{Method: "weighted", N: n, H: h, SigH: 1 / math.Sqrt(sw), Chi2: chi2, DOF: n - 1,
		RMS: math.Sqrt(rr / float64(n)), Pec: pec, Iterations: it, HubbleTime: HubbleTime(h)}
	f.SigHScat = f.SigH * math.Sqrt(chi2/float64(n-1))
	return f, nil
}

// Residual is a point with its fitted velocity H d, the residual v - H d and the residual in units of its
// effective error (0 for the plain fit with no errors).
type Residual struct {
	Point
	VFit float64
	R    float64
	Pull float64
}

// Residuals are the residuals of the points about the fit f.
func Residuals(pts []Point, f Fit) []Residual {
	out := make([]Residual, len(pts))
	for i, p := range pts {
		vf := f.H * p.D
		r := p.V - vf
		pull := 0.0
		if f.Method == "weighted" {
			pull = r / Sigma(p, f.H, f.Pec)
		} else if f.RMS > 0 {
			pull = r / (f.RMS * math.Sqrt(float64(f.N)/float64(f.N-1)))
		}
		out[i] = Residual{Point: p, VFit: vf, R: r, Pull: pull}
	}
	return out
}

// Correct multiplies each velocity cz by 1 + (1 - q0) z/2, the first-order term by which the luminosity distance of
// a galaxy at redshift z = v/c exceeds cz/H0. With it, v = H0 d holds for luminosity distances out to z of about 0.1.
// The error of the velocity scales with it.
func Correct(pts []Point, q0 float64) []Point {
	out := make([]Point, len(pts))
	for i, p := range pts {
		k := 1 + (1-q0)*p.V/C/2
		out[i] = Point{Name: p.Name, D: p.D, SigD: p.SigD, V: p.V * k, SigV: p.SigV * k}
	}
	return out
}

// MaxD keeps the points with d at most dmax.
func MaxD(pts []Point, dmax float64) []Point {
	var out []Point
	for _, p := range pts {
		if p.D <= dmax {
			out = append(out, p)
		}
	}
	return out
}

// Synthetic is a set of n galaxies on the law v = h d: true distances uniform from dmin to dmax, measured
// distances with the relative error rel (as from a distance modulus with the error 5 log10(e) rel), velocities with
// the peculiar spread pec. The error of each distance is rel times the measured distance.
func Synthetic(n int, h, pec, rel, dmin, dmax float64, seed int64) []Point {
	g := rand.New(rand.NewSource(seed))
	pts := make([]Point, n)
	for i := range pts {
		d := dmin + (dmax-dmin)*g.Float64()
		dm := d * math.Pow(10, 0.2*(5*math.Log10(math.E)*rel)*g.NormFloat64())
		pts[i] = Point{Name: "s" + strconv.Itoa(i), D: dm, SigD: rel * dm, V: h*d + pec*g.NormFloat64()}
	}
	return pts
}

// Table is a CSV table: the names of the columns and the rows. Lines that start with # are comments.
type Table struct {
	Cols map[string]int
	Rows [][]string
}

// ReadTable reads a CSV table with a header line after any comment lines.
func ReadTable(r io.Reader) (Table, error) {
	cr := csv.NewReader(r)
	cr.Comment = '#'
	cr.FieldsPerRecord = -1
	recs, err := cr.ReadAll()
	if err != nil {
		return Table{}, err
	}
	if len(recs) == 0 {
		return Table{}, errors.New("no header")
	}
	t := Table{Cols: map[string]int{}}
	for i, c := range recs[0] {
		t.Cols[strings.TrimSpace(c)] = i
	}
	t.Rows = recs[1:]
	return t, nil
}

// Col is a column of a table as numbers; an empty field is NaN.
func (t Table) Col(name string) ([]float64, error) {
	i, ok := t.Cols[name]
	if !ok {
		return nil, fmt.Errorf("no column %q", name)
	}
	out := make([]float64, len(t.Rows))
	for k, row := range t.Rows {
		if i >= len(row) || strings.TrimSpace(row[i]) == "" {
			out[k] = math.NaN()
			continue
		}
		x, err := strconv.ParseFloat(strings.TrimSpace(row[i]), 64)
		if err != nil {
			return nil, fmt.Errorf("column %q, row %d: %v", name, k+1, err)
		}
		out[k] = x
	}
	return out, nil
}

// Names is a column of a table as text.
func (t Table) Names(name string) ([]string, error) {
	i, ok := t.Cols[name]
	if !ok {
		return nil, fmt.Errorf("no column %q", name)
	}
	out := make([]string, len(t.Rows))
	for k, row := range t.Rows {
		if i < len(row) {
			out[k] = strings.TrimSpace(row[i])
		}
	}
	return out, nil
}

// Columns names the columns of the points in a table. VScale multiplies the velocity column and its error (C for
// a column of redshifts). SigD or SigV may be empty for no error.
type Columns struct {
	Name, D, SigD, V, SigV string
	VScale                 float64
}

// Points reads the points of a table by the columns c. Rows with no distance or no velocity are left out.
func (t Table) Points(c Columns) ([]Point, error) {
	names, err := t.Names(c.Name)
	if err != nil {
		return nil, err
	}
	get := func(col string) ([]float64, error) {
		if col == "" {
			return make([]float64, len(t.Rows)), nil
		}
		return t.Col(col)
	}
	d, err := get(c.D)
	if err != nil {
		return nil, err
	}
	sd, err := get(c.SigD)
	if err != nil {
		return nil, err
	}
	v, err := get(c.V)
	if err != nil {
		return nil, err
	}
	sv, err := get(c.SigV)
	if err != nil {
		return nil, err
	}
	k := c.VScale
	if k == 0 {
		k = 1
	}
	var pts []Point
	for i := range t.Rows {
		if math.IsNaN(d[i]) || math.IsNaN(v[i]) {
			continue
		}
		p := Point{Name: names[i], D: d[i], SigD: sd[i], V: k * v[i], SigV: k * sv[i]}
		if math.IsNaN(p.SigD) {
			p.SigD = 0
		}
		if math.IsNaN(p.SigV) {
			p.SigV = 0
		}
		pts = append(pts, p)
	}
	return pts, nil
}

// Solar is the fit of Hubble (1929), which solves at once for the slope K and the motion of the Sun (X, Y, Z):
//
//	v = K d + X cos(ra) cos(dec) + Y sin(ra) cos(dec) + Z sin(dec),
//
// by least squares with equal weights. The errors come from the scatter of the residuals, s^2 = sum(r^2)/(n-4).
type Solar struct {
	N     int        `json:"n"`
	K     float64    `json:"k"` // km/s per Mpc
	X     float64    `json:"x"` // km/s
	Y     float64    `json:"y"`
	Z     float64    `json:"z"`
	Sig   [4]float64 `json:"sigma"`     // the errors of K, X, Y, Z
	Speed float64    `json:"speed_kms"` // sqrt(X^2 + Y^2 + Z^2)
	RMS   float64    `json:"rms_kms"`
}

// Sky is a point with its direction on the sky, in degrees.
type Sky struct {
	Point
	RA, Dec float64
}

// SolarFit is the fit of Hubble's form to the points with their directions.
func SolarFit(pts []Sky) (Solar, error) {
	n := len(pts)
	if n < 5 {
		return Solar{}, fmt.Errorf("%d points: the fit with the solar motion needs at least 5", n)
	}
	var a [4][4]float64
	var b [4]float64
	row := func(p Sky) [4]float64 {
		ra, dec := p.RA*math.Pi/180, p.Dec*math.Pi/180
		return [4]float64{p.D, math.Cos(ra) * math.Cos(dec), math.Sin(ra) * math.Cos(dec), math.Sin(dec)}
	}
	for _, p := range pts {
		if !(p.D > 0) {
			return Solar{}, fmt.Errorf("point %q: d %g", p.Name, p.D)
		}
		x := row(p)
		for i := 0; i < 4; i++ {
			b[i] += x[i] * p.V
			for j := 0; j < 4; j++ {
				a[i][j] += x[i] * x[j]
			}
		}
	}
	inv, ok := invert4(a)
	if !ok {
		return Solar{}, errors.New("the directions do not fix the solar motion")
	}
	var c [4]float64
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			c[i] += inv[i][j] * b[j]
		}
	}
	var rr float64
	for _, p := range pts {
		x := row(p)
		r := p.V - (c[0]*x[0] + c[1]*x[1] + c[2]*x[2] + c[3]*x[3])
		rr += r * r
	}
	s2 := rr / float64(n-4)
	f := Solar{N: n, K: c[0], X: c[1], Y: c[2], Z: c[3], RMS: math.Sqrt(rr / float64(n)),
		Speed: math.Sqrt(c[1]*c[1] + c[2]*c[2] + c[3]*c[3])}
	for i := 0; i < 4; i++ {
		f.Sig[i] = math.Sqrt(s2 * inv[i][i])
	}
	return f, nil
}

// invert4 inverts a 4 by 4 matrix by Gauss-Jordan elimination with partial pivoting.
func invert4(m [4][4]float64) ([4][4]float64, bool) {
	var inv [4][4]float64
	for i := range inv {
		inv[i][i] = 1
	}
	for col := 0; col < 4; col++ {
		piv := col
		for r := col + 1; r < 4; r++ {
			if math.Abs(m[r][col]) > math.Abs(m[piv][col]) {
				piv = r
			}
		}
		if math.Abs(m[piv][col]) < 1e-300 {
			return inv, false
		}
		m[col], m[piv] = m[piv], m[col]
		inv[col], inv[piv] = inv[piv], inv[col]
		k := m[col][col]
		for j := 0; j < 4; j++ {
			m[col][j] /= k
			inv[col][j] /= k
		}
		for r := 0; r < 4; r++ {
			if r == col {
				continue
			}
			f := m[r][col]
			for j := 0; j < 4; j++ {
				m[r][j] -= f * m[col][j]
				inv[r][j] -= f * inv[col][j]
			}
		}
	}
	return inv, true
}
