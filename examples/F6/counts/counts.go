// Package counts holds the probabilities of counts for F6 Chapter 1: the binomial distribution of passes, the
// efficiency of a selection with its uncertainty, the Poisson distribution and its tail, and the estimate of a
// background from sidebands. It also reads the four-lepton events of the CMS open data. Masses are in GeV, as the
// rest energy m c².
package counts

import (
	"encoding/csv"
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
)

// region binomial
// Binomial returns the probability of k passes in n independent trials,
// each of which passes with the probability eps.
func Binomial(k, n int, eps float64) float64 {
	if k < 0 || k > n {
		return 0
	}
	lc := lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1) // ln of n!/(k!(n-k)!)
	switch {
	case eps == 0:
		return b2f(k == 0)
	case eps == 1:
		return b2f(k == n)
	}
	return math.Exp(lc + float64(k)*math.Log(eps) + float64(n-k)*math.Log1p(-eps))
}

// endregion

// region efficiency
// Efficiency returns the estimate k/n of an efficiency from k passes
// in n trials, and its standard uncertainty sqrt(eps(1-eps)/n).
func Efficiency(k, n int) (eps, u float64) {
	eps = float64(k) / float64(n)
	return eps, math.Sqrt(eps * (1 - eps) / float64(n))
}

// AllPass returns the largest inefficiency 1-eps that still leaves the
// probability 1-cl of seeing all n trials pass: eps^n = 1-cl.
func AllPass(n int, cl float64) float64 {
	return -math.Expm1(math.Log(1-cl) / float64(n))
}

// endregion

// region simulate
// Simulate runs n trials that each pass with the probability eps, drawing
// from r, and returns the number that pass.
func Simulate(n int, eps float64, r *rand.Rand) int {
	k := 0
	for range n {
		if r.Float64() < eps {
			k++
		}
	}
	return k
}

// endregion

// region poisson
// Poisson returns the probability of k counts when the mean is mu.
func Poisson(k int, mu float64) float64 {
	if k < 0 {
		return 0
	}
	if mu == 0 {
		return b2f(k == 0)
	}
	return math.Exp(float64(k)*math.Log(mu) - mu - lgamma(k+1))
}

// Tail returns the probability of k or more counts when the mean is mu.
// It adds the terms from k upward, so a small tail keeps its digits.
func Tail(k int, mu float64) float64 {
	if k <= 0 {
		return 1
	}
	sum, term := 0.0, Poisson(k, mu)
	for j := k; term > 1e-17*sum || j < int(mu)+1; j++ {
		sum += term
		term *= mu / float64(j+1)
	}
	return sum
}

// endregion

// region draw
// Draw returns a count from the Poisson distribution of mean mu, by
// multiplying uniform numbers until their product falls below exp(-mu).
func Draw(mu float64, r *rand.Rand) int {
	limit, k, p := math.Exp(-mu), 0, r.Float64()
	for p > limit {
		k++
		p *= r.Float64()
	}
	return k
}

// endregion

// region sideband
// Sideband returns the background expected in a window of width w when
// the sidebands, of total width ws, hold n events: b = n w/ws, with the
// standard uncertainty sqrt(n) w/ws.
func Sideband(n int, ws, w float64) (b, u float64) {
	return float64(n) * w / ws, math.Sqrt(float64(n)) * w / ws
}

// endregion

// Event is one event of four leptons: its final state, its year and its mass.
type Event struct {
	Channel string  // 4mu, 4e or 2e2mu
	Year    int     // 2011 or 2012
	M       float64 // the mass of the four leptons, GeV
}

// region read
// Read returns the events of the extract events.csv of cms-higgs4l.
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
	var ev []Event
	for _, r := range rows[1:] {
		year, err1 := strconv.Atoi(r[col["year"]])
		m, err2 := strconv.ParseFloat(r[col["M"]], 64)
		if err1 != nil || err2 != nil {
			return nil, fmt.Errorf("event %s: bad year or mass", r[col["Event"]])
		}
		ev = append(ev, Event{r[col["channel"]], year, m})
	}
	return ev, nil
}

// Count returns the number of events with lo <= M < hi.
func Count(ev []Event, lo, hi float64) int {
	n := 0
	for _, e := range ev {
		if lo <= e.M && e.M < hi {
			n++
		}
	}
	return n
}

// endregion

func lgamma(n int) float64 {
	v, _ := math.Lgamma(float64(n))
	return v
}

func b2f(b bool) float64 {
	if b {
		return 1
	}
	return 0
}
