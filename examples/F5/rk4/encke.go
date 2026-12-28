package rk4

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"strconv"
)

// region gm

// GM holds the gravitational parameters of the Sun and of the barycentres of
// the planets with their moons (for the Earth, the Earth and the Moon), in
// km³/s², from the ephemeris DE440 (Park and others 2021).
var GM = map[string]float64{
	"sun": 132712440041.279419, "mercury": 22031.868551, "venus": 324858.592, "earth": 403503.235625,
	"mars": 42828.375816, "jupiter": 126712764.1, "saturn": 37940584.8418, "uranus": 5794556.4,
	"neptune": 6836527.10058,
}

// AU is the astronomical unit in km, and C the speed of light in au/day.
const (
	AU = 149597870.7
	C  = 299792.458 * 86400 / AU
)

// gmAU turns a GM in km³/s² into au³/day².
func gmAU(gm float64) float64 {
	return gm * 86400 * 86400 / (AU * AU * AU)
}

// endregion

// Vector is a position in au and a velocity in au/day at the time JD (TDB),
// from the barycentre of the Solar System.
type Vector struct {
	JD   float64
	X, V [3]float64
}

// ReadVectors reads extract/vectors.csv of the data set horizons-encke and
// returns the rows of each body in the order of time.
func ReadVectors(path string) (map[string][]Vector, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	recs, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, err
	}
	out := map[string][]Vector{}
	for _, r := range recs[1:] {
		var v [7]float64
		for i, s := range append([]string{r[0]}, r[3:9]...) {
			if v[i], err = strconv.ParseFloat(s, 64); err != nil {
				return nil, fmt.Errorf("%s: %v", path, err)
			}
		}
		out[r[2]] = append(out[r[2]], Vector{v[0], [3]float64{v[1], v[2], v[3]}, [3]float64{v[4], v[5], v[6]}})
	}
	return out, nil
}

// region gravity

// Gravity returns the right side of the equations of motion of the bodies
// with the parameters gm (in au³/day²) and of a comet. The state holds the
// position and the velocity of each body and then of the comet, 6 numbers for
// each. Every body pulls every other one and the comet. The comet has no mass,
// so it pulls nothing.
func Gravity(gm []float64) Func {
	nb := len(gm)
	return func(t float64, y, dy []float64) {
		for i := 0; i <= nb; i++ {
			copy(dy[6*i:6*i+3], y[6*i+3:6*i+6])
			dy[6*i+3], dy[6*i+4], dy[6*i+5] = 0, 0, 0
			for j := 0; j < nb; j++ {
				if j == i {
					continue
				}
				dx := y[6*j] - y[6*i]
				dyy := y[6*j+1] - y[6*i+1]
				dz := y[6*j+2] - y[6*i+2]
				r2 := dx*dx + dyy*dyy + dz*dz
				s := gm[j] / (r2 * math.Sqrt(r2))
				dy[6*i+3] += s * dx
				dy[6*i+4] += s * dyy
				dy[6*i+5] += s * dz
			}
		}
	}
}

// endregion

// region forces

// Jets returns the push of the gas that the Sun boils off the comet, in the
// model of Marsden, Sekanina and Yeomans (1973) with the parameters of the
// orbit solution of JPL. The push has a part A1 g(r) away from the Sun and a
// part A2 g(r) along the orbit, at right angles to r. The function g(r) is 1
// at about 1 au and falls fast beyond 3 au. r and v are relative to the Sun.
func Jets(r, v [3]float64) [3]float64 {
	const a1, a2 = 8.711928501725e-11, 3.211550356355e-12 // au/day²
	d := math.Sqrt(r[0]*r[0] + r[1]*r[1] + r[2]*r[2])
	q := d / 2.808
	g := 0.1112620426 * math.Pow(q, -2.15) * math.Pow(1+math.Pow(q, 5.093), -4.6142)
	h := cross(r, v)
	t := cross(h, r)
	tn := math.Sqrt(t[0]*t[0] + t[1]*t[1] + t[2]*t[2])
	var a [3]float64
	for i := range 3 {
		a[i] = g * (a1*r[i]/d + a2*t[i]/tn)
	}
	return a
}

// Relativity returns the first correction of general relativity to the pull
// of the Sun, with the parameter mu = GM of the Sun in au³/day²:
// mu/(c² r³) ((4 mu/r - v²) r + 4 (r·v) v).
func Relativity(mu float64, r, v [3]float64) [3]float64 {
	r2 := r[0]*r[0] + r[1]*r[1] + r[2]*r[2]
	d := math.Sqrt(r2)
	v2 := v[0]*v[0] + v[1]*v[1] + v[2]*v[2]
	rv := r[0]*v[0] + r[1]*v[1] + r[2]*v[2]
	s := mu / (C * C * r2 * d)
	var a [3]float64
	for i := range 3 {
		a[i] = s * ((4*mu/d-v2)*r[i] + 4*rv*v[i])
	}
	return a
}

func cross(a, b [3]float64) [3]float64 {
	return [3]float64{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}

// endregion

// Model says what pulls the comet: the bodies named, the first of which must
// be "sun", and, when asked, the jets and the correction of relativity.
type Model struct {
	Bodies           []string
	Jets, Relativity bool
}

// region model

// Func returns the right side of the equations of motion of the model. The
// comet is the last body of the state.
func (m Model) Func() Func {
	gm := make([]float64, len(m.Bodies))
	for i, b := range m.Bodies {
		gm[i] = gmAU(GM[b])
	}
	pull, c := Gravity(gm), 6*len(gm)
	return func(t float64, y, dy []float64) {
		pull(t, y, dy)
		var r, v [3]float64
		for i := range 3 {
			r[i], v[i] = y[c+i]-y[i], y[c+3+i]-y[3+i]
		}
		var a, b [3]float64
		if m.Jets {
			a = Jets(r, v)
		}
		if m.Relativity {
			b = Relativity(gm[0], r, v)
		}
		for i := range 3 {
			dy[c+3+i] += a[i] + b[i]
		}
	}
}

// endregion

// Track is the run of a comet against Horizons: at each row of the data, the
// time JD, the distance R of the computed comet from the computed Sun in au,
// and the distance Err between the computed and the Horizons positions of
// the comet from the Sun, in km.
type Track struct {
	JD, R, Err  []float64
	Steps, Lost int
}

// region run

// Run follows the comet of the model from the first row of the data to the
// last. The first body of the model must be the Sun. With h > 0 it takes fixed RK4 steps of h days; otherwise it adapts
// the step to the tolerance tol.
func Run(data map[string][]Vector, m Model, h, tol float64) Track {
	var y []float64
	for _, b := range append(m.Bodies, "encke") {
		v := data[b][0]
		y = append(y, v.X[0], v.X[1], v.X[2], v.V[0], v.V[1], v.V[2])
	}
	f := m.Func()
	s := Solver{F: f, T: data["encke"][0].JD, Y: y, H: 1, Tol: tol}
	var tr Track
	c := 6 * len(m.Bodies)
	for k, want := range data["encke"] {
		if k > 0 && h > 0 {
			n := int(math.Round((want.JD - s.T) / h))
			s.Y = Fixed(Step, f, s.T, s.Y, h, n)
			s.T, s.Steps = want.JD, s.Steps+n
		} else if k > 0 {
			s.To(want.JD)
		}
		sun := data["sun"][k]
		var e2, r2 float64
		for i := range 3 {
			r := s.Y[c+i] - s.Y[i]
			d := r - (want.X[i] - sun.X[i])
			e2 += d * d
			r2 += r * r
		}
		tr.JD = append(tr.JD, want.JD)
		tr.R = append(tr.R, math.Sqrt(r2))
		tr.Err = append(tr.Err, AU*math.Sqrt(e2))
	}
	tr.Steps, tr.Lost = s.Steps, s.Lost
	return tr
}

// endregion
