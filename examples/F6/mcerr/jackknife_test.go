// The tests of F6 Chapter 6, part 2. The jackknife is tested where its answer is known exactly: the error of a
// mean, s/sqrt(N), and the variance with 1/N, whose corrected value is s^2. Then come the numbers that the text
// prints for the periods of the two pendulums, the failures of resampling, and the crossings of a swing.
package mcerr

import (
	"math"
	"testing"
)

func varN(x []float64) float64 {
	s, n := SD(x), float64(len(x))
	return s * s * (n - 1) / n
}

// TestJackMean: the jackknife error of a mean is s/sqrt(N) and its bias is zero, for both pendulums.
func TestJackMean(t *testing.T) {
	for _, x := range [][]float64{Long, Short} {
		loo, est, err := Jackknife(x, Mean)
		near(t, "jackknife error of the mean", err, SD(x)/math.Sqrt(float64(len(x))), 1e-12)
		near(t, "corrected mean", est, Mean(x), 1e-12)
		for i := range x {
			// each jackknife mean is its reading reflected through the mean and shrunk by N - 1
			near(t, "reflection", loo[i]-Mean(x), -(x[i]-Mean(x))/float64(len(x)-1), 1e-12)
		}
	}
	loo, _, err := Jackknife(Long, Mean)
	near(t, "error, long pendulum", err, 0.013656, 5e-7)
	near(t, "smallest jackknife mean", Quantile(loo, 0), 2.0186, 5e-5)
	near(t, "largest jackknife mean", Quantile(loo, 1), 2.0314, 5e-5)
}

// TestJackVar: the jackknife turns the variance with 1/N into s^2, for any sample.
func TestJackVar(t *testing.T) {
	for _, x := range [][]float64{Long, Short, {1, 2, 6}} {
		_, est, _ := Jackknife(x, varN)
		near(t, "corrected variance", est, SD(x)*SD(x), 1e-12)
	}
	_, est, _ := Jackknife(Long, varN)
	near(t, "variance with 1/N", varN(Long), 0.0026107, 5e-8)
	near(t, "bias", varN(Long)-est, -0.0001865, 5e-8)
}

// TestJackG: the bias and the error of g = 4 pi^2 L/T^2 from the mean period, against second-order propagation.
func TestJackG(t *testing.T) {
	g := func(x []float64) float64 { return 4 * math.Pi * math.Pi * 1.00 / (Mean(x) * Mean(x)) }
	_, est, err := Jackknife(Long, g)
	sT, T := SD(Long)/math.Sqrt(15), Mean(Long)
	near(t, "g", g(Long), 9.637, 5e-4)
	near(t, "bias", g(Long)-est, 0.00132, 5e-6)
	near(t, "bias formula", 3*g(Long)*sT*sT/(T*T), 0.00132, 5e-6)
	near(t, "error", err, 0.130, 5e-4)
	near(t, "propagated error", 2*g(Long)*sT/T, 0.130, 5e-4)
}

// TestJackMedian: the 15 jackknife medians take two values, and the corrected median lies above every reading.
func TestJackMedian(t *testing.T) {
	loo, est, err := Jackknife(Long, Median)
	n203, n2015 := 0, 0
	for _, v := range loo {
		switch {
		case math.Abs(v-2.03) < 1e-9:
			n203++
		case math.Abs(v-2.015) < 1e-9:
			n2015++
		default:
			t.Errorf("jackknife median %.4f", v)
		}
	}
	if n203 != 7 || n2015 != 8 {
		t.Errorf("2.03 %d times and 2.015 %d times, want 7 and 8", n203, n2015)
	}
	near(t, "corrected median", est, 2.142, 5e-4)
	near(t, "error of the median", err, 0.028, 5e-4)
	if est <= Quantile(Long, 1) {
		t.Errorf("corrected median %.3f, not above the longest period", est)
	}
}

// TestJackPairs: the ratio of the mean periods, with its jackknife bias and error, against propagation.
func TestJackPairs(t *testing.T) {
	est, err := JackPairs(Long, Short, Ratio)
	near(t, "corrected ratio", est, 2.0305, 5e-5)
	near(t, "bias", Ratio(Long, Short)-est, 0.00022, 5e-6)
	near(t, "error", err, 0.02531, 5e-6)
	near(t, "propagated", PropRatio(Long, Short), 0.02532, 5e-6)
}

// TestBlockBoot: on an AR(1) chain, the block bootstrap of single points gives the naive error, and blocks of 256
// steps give the exact error within the uncertainty of 64 blocks.
func TestBlockBoot(t *testing.T) {
	x := AR1(1<<14, 0.9, seed(70))
	exact := math.Sqrt(BlockAR1(0.9, len(x)) / float64(len(x)))
	b1 := SD(BlockBoot(x, 1, Mean, 2000, seed(71)))
	if math.Abs(b1/Blocks(x, 1)-1) > 0.05 {
		t.Errorf("blocks of 1: block bootstrap %.5f, naive %.5f", b1, Blocks(x, 1))
	}
	b256 := SD(BlockBoot(x, 256, Mean, 2000, seed(72)))
	if math.Abs(b256/exact-1) > 3/math.Sqrt(2*63) {
		t.Errorf("blocks of 256: block bootstrap %.5f, exact %.5f", b256, exact)
	}
}

// TestMax: the bootstrap samples of the largest of 50 readings hold the largest reading with the probability
// 1 - (1 - 1/50)^50, and none goes above it.
func TestMax(t *testing.T) {
	r := seed(73)
	u := make([]float64, 50)
	for i := range u {
		u[i] = r.Float64()
	}
	b := Bootstrap(u, Max, 10000, seed(74))
	top := 0
	for _, v := range b {
		if v > Max(u) {
			t.Fatalf("bootstrap maximum %.5f above the largest reading %.5f", v, Max(u))
		}
		if v == Max(u) {
			top++
		}
	}
	p := 1 - math.Pow(0.98, 50)
	near(t, "fraction with the largest reading", float64(top)/10000, p, 4*math.Sqrt(p*(1-p)/10000))
}

// TestCrossings: the crossings of ten swings of a sine with an offset and a period of 1.8 s, read 100 times a second.
func TestCrossings(t *testing.T) {
	var ts, w []float64
	for i := range 1800 {
		tt := float64(i) / 100
		ts = append(ts, tt)
		w = append(w, 0.003+0.5*math.Sin(2*math.Pi*(tt-0.3)/1.8))
	}
	c := Crossings(ts, w, 0.9)
	if len(c) != 10 {
		t.Fatalf("%d crossings, want 10", len(c))
	}
	near(t, "first crossing", c[0], 0.3, 2e-4)
	for _, p := range Diffs(c) {
		near(t, "period", p, 1.8, 2e-4)
	}
}
