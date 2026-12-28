// Package posterior computes the posteriors of F6 Chapter 4 on grids: Bayes' theorem for one and two
// parameters, the posterior of a Poisson mean under three priors, and the distance moduli of type Ia
// supernovae of DES-SN5YR against a kinematic model of the expansion.
package posterior

import (
	"bufio"
	"errors"
	"math"
	"os"
	"sort"
	"strconv"
	"strings"

	"github.com/tamnd/physics3-handbook/examples/F6/likelihood"
)

// region grid1
// Grid holds a posterior density on the midpoints X of n equal cells of width DX.
type Grid struct {
	X, P []float64
	DX   float64
}

// Posterior evaluates logPost, the log of likelihood times prior up to a constant,
// at the midpoints of n cells from lo to hi, and normalises it so that the sum
// of P times DX is 1. The sum is the evidence of Bayes' theorem, on the grid.
func Posterior(logPost func(float64) float64, lo, hi float64, n int) Grid {
	g := Grid{X: make([]float64, n), P: make([]float64, n), DX: (hi - lo) / float64(n)}
	top := math.Inf(-1)
	for i := range g.X {
		g.X[i] = lo + (float64(i)+0.5)*g.DX
		g.P[i] = logPost(g.X[i])
		top = math.Max(top, g.P[i])
	}
	sum := 0.0
	for i := range g.P {
		g.P[i] = math.Exp(g.P[i] - top) // subtract the top: no overflow
		sum += g.P[i] * g.DX
	}
	for i := range g.P {
		g.P[i] /= sum
	}
	return g
}

// endregion

// Mean returns the mean of the posterior on the grid.
func (g Grid) Mean() float64 {
	s := 0.0
	for i, x := range g.X {
		s += x * g.P[i] * g.DX
	}
	return s
}

// SD returns the standard deviation of the posterior on the grid.
func (g Grid) SD() float64 {
	m, s := g.Mean(), 0.0
	for i, x := range g.X {
		s += (x - m) * (x - m) * g.P[i] * g.DX
	}
	return math.Sqrt(s)
}

// Mode returns the midpoint of the cell with the largest density.
func (g Grid) Mode() float64 {
	best := 0
	for i := range g.P {
		if g.P[i] > g.P[best] {
			best = i
		}
	}
	return g.X[best]
}

// Quantile returns the x below which the posterior holds the probability p. The
// probability grows linearly across each cell.
func (g Grid) Quantile(p float64) float64 {
	c := 0.0
	for i := range g.P {
		step := g.P[i] * g.DX
		if c+step >= p {
			return g.X[i] - g.DX/2 + g.DX*(p-c)/step
		}
		c += step
	}
	return g.X[len(g.X)-1] + g.DX/2
}

// Below returns the probability that the parameter is below x.
func (g Grid) Below(x float64) float64 {
	c := 0.0
	for i := range g.P {
		lo := g.X[i] - g.DX/2
		switch {
		case x >= lo+g.DX:
			c += g.P[i] * g.DX
		case x > lo:
			c += g.P[i] * (x - lo)
		}
	}
	return c
}

// region hpd
// HPD returns the interval of highest density that holds the probability p: the cells of the largest
// density, taken in turn until they hold p. For a posterior with one peak the cells touch, and the
// interval is the shortest one with the probability p.
func (g Grid) HPD(p float64) (lo, hi float64) {
	idx := make([]int, len(g.P))
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return g.P[idx[a]] > g.P[idx[b]] })
	lo, hi = math.Inf(1), math.Inf(-1)
	c := 0.0
	for _, i := range idx {
		lo, hi = math.Min(lo, g.X[i]-g.DX/2), math.Max(hi, g.X[i]+g.DX/2)
		if c += g.P[i] * g.DX; c >= p {
			break
		}
	}
	return lo, hi
}

// endregion

// At returns the density at x, linear between the midpoints of the cells and zero outside the grid.
func (g Grid) At(x float64) float64 {
	f := (x - g.X[0]) / g.DX
	if f < -0.5 || f > float64(len(g.X))-0.5 {
		return 0
	}
	i := int(math.Floor(f))
	switch {
	case i < 0:
		return g.P[0]
	case i >= len(g.X)-1:
		return g.P[len(g.X)-1]
	}
	w := f - float64(i)
	return (1-w)*g.P[i] + w*g.P[i+1]
}

// region priors
// The log of three priors of a Poisson mean, each up to a constant.
func FlatPrior(mu float64) float64     { return 0 }                   // flat in mu
func JeffreysPrior(mu float64) float64 { return -0.5 * math.Log(mu) } // flat in the square root of mu
func LogPrior(mu float64) float64      { return -math.Log(mu) }       // flat in ln mu

// PoissonPost returns the log of the posterior of a Poisson mean, up to a constant, for k counts and
// the log prior logPrior: the likelihood of Chapter 2 times the prior.
func PoissonPost(k int, logPrior func(float64) float64) func(float64) float64 {
	return func(mu float64) float64 { return likelihood.LogPoisson(k, mu) + logPrior(mu) }
}

// endregion

// region grid2
// Grid2 holds a posterior density on a grid of nx by ny cells: P[i][j] at X[i], Y[j].
type Grid2 struct {
	X, Y   []float64
	P      [][]float64
	DX, DY float64
}

// Posterior2 is Posterior for two parameters.
func Posterior2(logPost func(x, y float64) float64, xlo, xhi float64, nx int,
	ylo, yhi float64, ny int) Grid2 {
	g := Grid2{DX: (xhi - xlo) / float64(nx), DY: (yhi - ylo) / float64(ny)}
	for i := 0; i < nx; i++ {
		g.X = append(g.X, xlo+(float64(i)+0.5)*g.DX)
	}
	for j := 0; j < ny; j++ {
		g.Y = append(g.Y, ylo+(float64(j)+0.5)*g.DY)
	}
	top, sum := math.Inf(-1), 0.0
	g.P = make([][]float64, nx)
	for i, x := range g.X {
		g.P[i] = make([]float64, ny)
		for j, y := range g.Y {
			g.P[i][j] = logPost(x, y)
			top = math.Max(top, g.P[i][j])
		}
	}
	for i := range g.P {
		for j := range g.P[i] {
			g.P[i][j] = math.Exp(g.P[i][j] - top)
			sum += g.P[i][j] * g.DX * g.DY
		}
	}
	for i := range g.P {
		for j := range g.P[i] {
			g.P[i][j] /= sum
		}
	}
	return g
}

// endregion

// region marginal
// MarginalX returns the posterior of the first parameter by itself: at each X, the density summed over
// the cells of the second parameter, times their width. The second parameter is integrated out.
func (g Grid2) MarginalX() Grid {
	m := Grid{X: g.X, P: make([]float64, len(g.X)), DX: g.DX}
	for i := range g.P {
		for j := range g.P[i] {
			m.P[i] += g.P[i][j] * g.DY
		}
	}
	return m
}

// endregion

// MarginalY returns the posterior of the second parameter by itself.
func (g Grid2) MarginalY() Grid {
	m := Grid{X: g.Y, P: make([]float64, len(g.Y)), DX: g.DY}
	for i := range g.P {
		for j := range g.P[i] {
			m.P[j] += g.P[i][j] * g.DX
		}
	}
	return m
}

// Mode returns the cell of the largest density.
func (g Grid2) Mode() (x, y float64) {
	bi, bj := 0, 0
	for i := range g.P {
		for j := range g.P[i] {
			if g.P[i][j] > g.P[bi][bj] {
				bi, bj = i, j
			}
		}
	}
	return g.X[bi], g.Y[bj]
}

// Mean returns the means of the two parameters.
func (g Grid2) Mean() (mx, my float64) {
	for i, x := range g.X {
		for j, y := range g.Y {
			w := g.P[i][j] * g.DX * g.DY
			mx += x * w
			my += y * w
		}
	}
	return mx, my
}

// Cov returns the standard deviations of the two parameters and their correlation.
func (g Grid2) Cov() (sx, sy, r float64) {
	mx, my := g.Mean()
	var vx, vy, cxy float64
	for i, x := range g.X {
		for j, y := range g.Y {
			w := g.P[i][j] * g.DX * g.DY
			vx += (x - mx) * (x - mx) * w
			vy += (y - my) * (y - my) * w
			cxy += (x - mx) * (y - my) * w
		}
	}
	return math.Sqrt(vx), math.Sqrt(vy), cxy / math.Sqrt(vx*vy)
}

// Level returns the density above which the cells hold the probability p: the line of
// that density on the grid encloses the smallest region with the probability p.
func (g Grid2) Level(p float64) float64 {
	var d []float64
	for i := range g.P {
		d = append(d, g.P[i]...)
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(d))) // largest density first
	c := 0.0
	for _, v := range d {
		c += v * g.DX * g.DY
		if c >= p {
			return v
		}
	}
	return 0
}

// Edge returns the largest density on the border of the grid divided by the largest density inside.
// A posterior that the grid covers has a small edge.
func (g Grid2) Edge() float64 {
	var top, edge float64
	nx, ny := len(g.X), len(g.Y)
	for i := range g.P {
		for j := range g.P[i] {
			top = math.Max(top, g.P[i][j])
			if i == 0 || j == 0 || i == nx-1 || j == ny-1 {
				edge = math.Max(edge, g.P[i][j])
			}
		}
	}
	return edge / top
}

// SN is one supernova of the Hubble diagram: its redshift, its distance modulus and the uncertainty of it.
type SN struct {
	Survey int
	Z      float64
	Mu, U  float64
}

// ReadSN reads the Hubble diagram of DES-SN5YR, the columns IDSURVEY, zHD, MU and MUERR_FINAL, and keeps
// the supernovae with zHD below zmax.
func ReadSN(path string, zmax float64) ([]SN, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	sc := bufio.NewScanner(f)
	if !sc.Scan() {
		return nil, errors.New("empty file")
	}
	col := map[string]int{}
	for i, name := range strings.Split(sc.Text(), ",") {
		col[name] = i
	}
	var out []SN
	for sc.Scan() {
		r := strings.Split(sc.Text(), ",")
		get := func(name string) float64 {
			v, _ := strconv.ParseFloat(r[col[name]], 64)
			return v
		}
		s := SN{Survey: int(get("IDSURVEY")), Z: get("zHD"), Mu: get("MU"), U: get("MUERR_FINAL")}
		if s.Z < zmax {
			out = append(out, s)
		}
	}
	return out, sc.Err()
}

// region model
// C is the speed of light in km/s. M70 is the absolute magnitude that DES-SN5YR subtracts
// from each corrected peak magnitude: mB_corr - MU in its metadata file, the same for every
// supernova. The release says that its moduli assume H0 = 70 km/s/Mpc.
const (
	C   = 299792.458
	M70 = -19.3232
)

// Mu70 returns the distance modulus at the redshift z for H0 = 70 km/s/Mpc, from the
// expansion of the luminosity distance to z^3 with the deceleration q0 and the jerk 1.
func Mu70(z, q0 float64) float64 {
	dl := C * z / 70 * (1 + (1-q0)*z/2 - (1-q0-3*q0*q0+1)*z*z/6) // Mpc
	return 5*math.Log10(dl) + 25
}

// LogLikeSN returns ln L(delta, q0) up to a constant: each modulus is Gaussian about
// Mu70(z, q0) + delta with its own uncertainty.
func LogLikeSN(sn []SN) func(delta, q0 float64) float64 {
	return func(delta, q0 float64) float64 {
		s := 0.0
		for _, p := range sn {
			r := (p.Mu - Mu70(p.Z, q0) - delta) / p.U
			s += r * r
		}
		return -s / 2
	}
}

// endregion

// H0 returns the Hubble constant in km/s/Mpc for the offset delta of the moduli and
// the absolute magnitude m of a type Ia supernova.
func H0(delta, m float64) float64 {
	return 70 * math.Pow(10, (m-M70-delta)/5)
}

// region lab
// MSH0ES is the absolute magnitude of a type Ia supernova that the SH0ES team calibrated with Cepheids
// (Riess and others, 2022), and USH0ES its uncertainty.
const (
	MSH0ES = -19.253
	USH0ES = 0.027
)

// PostH0 returns the posterior of H0 on n cells from lo to hi, with a flat prior on H0. The likelihood
// of the supernovae enters through delta, the posterior of the offset with q0 integrated out. The
// absolute magnitude has a Gaussian prior of mean m and width um, and is integrated out on nm cells
// across six widths on either side.
func PostH0(delta Grid, m, um, lo, hi float64, n, nm int) Grid {
	dm := 12 * um / float64(nm)
	return Posterior(func(h float64) float64 {
		s := 0.0
		for k := 0; k < nm; k++ {
			mk := m - 6*um + (float64(k)+0.5)*dm
			z := (mk - m) / um
			s += delta.At(mk-M70-5*math.Log10(h/70)) * math.Exp(-z*z/2)
		}
		return math.Log(s)
	}, lo, hi, n)
}

// endregion

// region update
// GammaUpdate returns the posterior of a Poisson mean for a gamma prior of shape a and rate b: the
// prior times the likelihood of the counts is the gamma density of shape a plus the sum of the counts,
// and rate b plus their number. Its mean is a/b, and its standard deviation is sqrt(a)/b.
func GammaUpdate(a, b float64, counts []int) (shape, rate float64) {
	shape, rate = a, b
	for _, k := range counts {
		shape += float64(k)
		rate++
	}
	return shape, rate
}

// endregion

// UpdateCounts are 20 simulated counts with the Poisson mean 6 per interval, the data of the moving
// figure bay-update. TestUpdateCounts draws them again from the seed.
var UpdateCounts = []int{5, 5, 6, 8, 5, 4, 5, 7, 9, 4, 7, 7, 6, 7, 10, 5, 5, 4, 6, 7}
