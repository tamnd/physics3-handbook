// Package fourlep holds the code of F6 Chapter 1, part 2: the Gaussian approximation of a Poisson tail, the noise of
// a detector set against a Gaussian, the mass of four leptons from their energies and momenta, a robust measure of
// the width of a peak, and the reading and counting of the CMS events of four leptons. Energies, momenta and masses
// are in GeV, as E, p c and m c².
package fourlep

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"slices"
	"strconv"
)

// region gauss
// GaussTail returns the probability that a Gaussian variable lies z or
// more standard deviations above its mean.
func GaussTail(z float64) float64 {
	return 0.5 * math.Erfc(z/math.Sqrt2)
}

// GaussApprox returns the Gaussian approximation of P(k >= n | mu): the
// tail above n - 1/2 of the Gaussian with the mean mu and the variance mu.
func GaussApprox(n int, mu float64) float64 {
	return GaussTail((float64(n) - 0.5 - mu) / math.Sqrt(mu))
}

// Sigmas returns the z whose one-sided Gaussian tail is p.
func Sigmas(p float64) float64 {
	return math.Sqrt2 * math.Erfcinv(2*p)
}

// endregion

// region expected
// Expected returns the number of samples, of n, that a Gaussian puts
// between lo and hi standard deviations from its mean.
func Expected(n int, lo, hi float64) float64 {
	return float64(n) * (GaussTail(lo) - GaussTail(hi))
}

// endregion

// region robust
// RobustSigma returns 1.4826 times the median of the absolute deviations
// from the median. For a Gaussian it is the standard deviation, and a few
// far values do not move it.
func RobustSigma(x []float64) float64 {
	med := median(x)
	d := make([]float64, len(x))
	for i, v := range x {
		d[i] = math.Abs(v - med)
	}
	return 1.4826 * median(d)
}

// endregion

func median(x []float64) float64 {
	s := slices.Clone(x)
	slices.Sort(s)
	n := len(s)
	if n%2 == 1 {
		return s[n/2]
	}
	return (s[n/2-1] + s[n/2]) / 2
}

// region mass
// Lepton is a lepton as the files give it: its type, its energy and the
// three components of its momentum, in GeV.
type Lepton struct {
	PID           int // 11 an electron, 13 a muon, negative for the antiparticle
	E, Px, Py, Pz float64
}

// Mass returns the mass of the leptons together: the square root of the
// square of their total energy less the square of their total momentum.
func Mass(ls ...Lepton) float64 {
	var e, px, py, pz float64
	for _, l := range ls {
		e, px, py, pz = e+l.E, px+l.Px, py+l.Py, pz+l.Pz
	}
	return math.Sqrt(max(e*e-px*px-py*py-pz*pz, 0))
}

// endregion

// Event is one event of four leptons as the files give it, with the mass
// M that the files print.
type Event struct {
	Run, Number int64
	Leptons     [4]Lepton
	M           float64
}

// region read
// Read returns the events of a CSV file of record 5200 of the CERN Open
// Data Portal, or of the extract events.csv, which has the same columns.
func Read(path string) ([]Event, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, err
	}
	col := map[string]int{}
	for i, name := range rows[0] {
		col[name] = i
	}
	var evs []Event
	for _, r := range rows[1:] {
		num := func(name string) float64 {
			i, ok := col[name]
			if !ok {
				if err == nil {
					err = fmt.Errorf("%s: no column %s", path, name)
				}
				return 0
			}
			v, e := strconv.ParseFloat(r[i], 64)
			if e != nil && err == nil {
				err = fmt.Errorf("%s: column %s: %w", path, name, e)
			}
			return v
		}
		ev := Event{Run: int64(num("Run")), Number: int64(num("Event")), M: num("M")}
		for i := range ev.Leptons {
			s := strconv.Itoa(i + 1)
			ev.Leptons[i] = Lepton{int(num("PID" + s)), num("E" + s), num("px" + s), num("py" + s), num("pz" + s)}
		}
		if err != nil {
			return nil, err
		}
		evs = append(evs, ev)
	}
	return evs, nil
}

// endregion

// region hist
// Hist counts the masses in n bins of the width w from lo.
func Hist(m []float64, lo, w float64, n int) []int {
	h := make([]int, n)
	for _, v := range m {
		if i := int(math.Floor((v - lo) / w)); i >= 0 && i < n {
			h[i]++
		}
	}
	return h
}

// Count returns the number of masses with lo <= m < hi.
func Count(m []float64, lo, hi float64) int {
	n := 0
	for _, v := range m {
		if lo <= v && v < hi {
			n++
		}
	}
	return n
}

// endregion
