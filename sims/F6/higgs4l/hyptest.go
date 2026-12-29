// The methods of the simulation higgs4l, the same as those of examples/F6/hyptest: the p-value of a count by the
// sum and by toys, the significance Z, the critical count and the power, and the scan of a window across the
// masses. The probabilities of counts and the reading of the events are those of examples/F6/counts.
package main

import (
	"encoding/csv"
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
)

// Poisson returns the probability of k counts when the mean is mu.
func Poisson(k int, mu float64) float64 {
	if k < 0 {
		return 0
	}
	if mu == 0 {
		if k == 0 {
			return 1
		}
		return 0
	}
	lg, _ := math.Lgamma(float64(k + 1))
	return math.Exp(float64(k)*math.Log(mu) - mu - lg)
}

// Tail returns the probability of k or more counts when the mean is mu.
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

// Draw returns a count from the Poisson distribution of mean mu.
func Draw(mu float64, r *rand.Rand) int {
	limit, k, p := math.Exp(-mu), 0, r.Float64()
	for p > limit {
		k++
		p *= r.Float64()
	}
	return k
}

// PValue returns the probability of n or more counts on the background b only.
func PValue(n int, b float64) float64 { return Tail(n, b) }

// Z returns the significance of the one-sided p-value p.
func Z(p float64) float64 { return math.Sqrt2 * math.Erfcinv(2*p) }

// P returns the one-sided p-value of the significance z.
func P(z float64) float64 { return 0.5 * math.Erfc(z/math.Sqrt2) }

// Critical returns the smallest count c whose p-value on b is at most alpha.
func Critical(b, alpha float64) int {
	c := int(b)
	for PValue(c, b) > alpha {
		c++
	}
	return c
}

// Power returns the probability that a count on b + s reaches c.
func Power(c int, b, s float64) float64 { return Tail(c, b+s) }

// Event is one event of four leptons: its final state, its year and its mass in GeV.
type Event struct {
	Channel string
	Year    int
	M       float64
}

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

// Point is the test of one window of a scan.
type Point struct {
	M      float64
	N, Nsb int
	B, P   float64
}

// Scan slides a window of 9 GeV from the centre lo to hi in steps of step, with sidebands from 7.5 to 22.5 GeV on
// each side, and tests the count of each window on its own background.
func Scan(ev []Event, lo, hi, step float64) []Point {
	var pts []Point
	for i := 0; lo+float64(i)*step <= hi+1e-9; i++ {
		m := lo + float64(i)*step
		n := Count(ev, m-4.5, m+4.5)
		nsb := Count(ev, m-22.5, m-7.5) + Count(ev, m+7.5, m+22.5)
		b := float64(nsb) * 9 / 30
		pts = append(pts, Point{m, n, nsb, b, PValue(n, b)})
	}
	return pts
}
