// The tests of F6 Chapter 6, part 1. Each method is first tested where the answer is known exactly: the AR(1)
// chain, whose integrated time is (1 + phi)/(2 (1 - phi)), and the mean, whose error is sigma/sqrt(N). Then come the
// numbers that the text prints: the chains on the posterior of 12 counts of Chapter 5, and the periods of the two
// pendulums. Each run has its own seed, so the numbers come out the same at each run.
package mcerr

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/likelihood"
	"github.com/tamnd/physics3-handbook/examples/F6/mcmc"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

func seed(k uint64) *rand.Rand { return rand.New(rand.NewPCG(2026, k)) }

// The flat posterior of 12 counts, mu^12 e^-mu/12!, with the mean 13 and the standard deviation sqrt(13).
func poisson12(x []float64) float64 {
	if x[0] <= 0 {
		return math.Inf(-1)
	}
	return likelihood.LogPoisson(12, x[0])
}

// TestTauAR1: the exact integrated time and the exact error from blocks of the AR(1) chain.
func TestTauAR1(t *testing.T) {
	near(t, "tau at 0.9", TauAR1(0.9), 9.5, 1e-12)
	near(t, "tau at 0.98", TauAR1(0.98), 49.5, 1e-9)
	near(t, "tau at 0", TauAR1(0), 0.5, 0)
	near(t, "F(1)", BlockAR1(0.9, 1), 1, 1e-12)
	near(t, "F(10)", BlockAR1(0.9, 10), 7.28, 0.005)
	near(t, "F(100)", BlockAR1(0.9, 100), 17.2, 0.005)
	near(t, "F(1000)", BlockAR1(0.9, 1000), 18.82, 0.005)
	// the sum 1 + 2 sum (1 - k/b) phi^k against the closed form
	for _, b := range []int{1, 2, 7, 64} {
		s := 1.0
		for k := 1; k < b; k++ {
			s += 2 * (1 - float64(k)/float64(b)) * math.Pow(0.9, float64(k))
		}
		near(t, "F(b) as a sum", BlockAR1(0.9, b), s, 1e-12)
	}
}

// TestToys: 400 AR(1) chains of 16 384 steps with phi = 0.9. The spread of their means is the true error,
// sqrt(19/16384) = 0.0341 to leading order; the error from tau, the error from blocks of 256 and the naive error
// of each chain are compared with it.
func TestToys(t *testing.T) {
	const n, toys = 1 << 14, 400
	rng := seed(10)
	means := make([]float64, toys)
	var eTau, eBlk, eNaive, tau float64
	for i := range means {
		x := AR1(n, 0.9, rng)
		means[i] = Mean(x)
		ti, _ := TauInt(x, 5)
		tau += ti / toys
		eTau += ErrMean(x, ti) / toys
		eBlk += Blocks(x, 256) / toys
		eNaive += SD(x) / math.Sqrt(n) / toys
	}
	truth := math.Sqrt(BlockAR1(0.9, n) / n)
	spread := SD(means)
	// the spread of 400 means has the relative error 1/sqrt(800) = 0.035
	near(t, "spread of the means against the exact error", spread, truth, 3*0.035*truth)
	near(t, "error from tau against the spread", eTau, spread, 0.1*truth)
	near(t, "error from blocks of 256 against the spread", eBlk, spread, 0.1*truth)
	near(t, "tau of the toys", tau, 9.5, 0.6)
	if eNaive > 0.3*truth {
		t.Errorf("naive error %.4f, want about a quarter of %.4f", eNaive, truth)
	}
	t.Logf("toys: spread %.4f, exact %.4f, from tau %.4f, from blocks %.4f, naive %.5f, tau %.3f", spread, truth,
		eTau, eBlk, eNaive, tau)
}

// TestAR1Chain: the chain of 2^20 steps with phi = 0.9 of @sec:mce-autocorrelation and @sec:mce-binning.
func TestAR1Chain(t *testing.T) {
	x := AR1(1<<20, 0.9, seed(1))
	n := float64(len(x))
	rho := Autocorr(x, 40)
	near(t, "rho(1)", rho[1], 0.8996, 5e-5)
	near(t, "rho(10)", rho[10], 0.3453, 5e-5)
	near(t, "rho(20)", rho[20], 0.1191, 5e-5)
	near(t, "rho(40)", rho[40], 0.0107, 5e-5)
	tau, w := TauInt(x, 5)
	near(t, "tau", tau, 9.278, 5e-4)
	if w != 47 {
		t.Errorf("window %d, want 47", w)
	}
	// the error of tau of Madras and Sokal, tau sqrt(2 (2W + 1)/n)
	near(t, "error of tau", tau*math.Sqrt(2*float64(2*w+1)/n), 0.125, 5e-4)
	near(t, "mean", Mean(x), -0.0030, 5e-5)
	near(t, "standard deviation", SD(x), 0.9976, 5e-5)
	near(t, "error of the mean", ErrMean(x, tau), 0.00420, 5e-6)
	near(t, "naive error", SD(x)/math.Sqrt(n), 0.000974, 5e-7)
	near(t, "exact error", math.Sqrt(2*TauAR1(0.9)/n), 0.00426, 5e-6)
	for _, c := range []struct {
		b    int
		want float64
	}{{1, 0.000974}, {4, 0.00183}, {16, 0.00305}, {64, 0.00391}, {256, 0.00414}, {512, 0.00417},
		{1024, 0.00416}, {4096, 0.00438}, {16384, 0.00371}} {
		near(t, "blocks", Blocks(x, c.b), c.want, 5e-6)
	}
	// tau from the plateau of the blocks of 512
	near(t, "tau from blocks", math.Pow(Blocks(x, 512)/(SD(x)/math.Sqrt(n)), 2)/2, 9.15, 0.005)
}

// TestOpening: two chains of a million steps on the posterior of 12 counts, with the step 8 and the step 0.35.
func TestOpening(t *testing.T) {
	cases := []struct {
		s                       float64
		k                       uint64
		acc, mean, tau, err, b4 float64
	}{
		{8, 2, 0.4574, 13.0067, 2.39, 0.0079, 0.0076},
		{0.35, 3, 0.9683, 12.9895, 240.9, 0.0786, 0.0758},
	}
	for _, c := range cases {
		ch, acc := mcmc.Metropolis(poisson12, []float64{12}, []float64{c.s}, 1000000, seed(c.k))
		x := mcmc.Column(ch, 0)
		tau, _ := TauInt(x, 5)
		near(t, "acceptance", float64(acc)/1e6, c.acc, 5e-5)
		near(t, "mean", Mean(x), c.mean, 5e-5)
		near(t, "naive error", SD(x)/1000, 0.0036, 5e-5)
		near(t, "tau", tau, c.tau, 0.005+c.tau*2e-4)
		near(t, "error", ErrMean(x, tau), c.err, 5e-5)
		near(t, "blocks of 4096", Blocks(x, 4096), c.b4, 5e-5)
		near(t, "effective sample size", 1e6/(2*tau), 1e6/(2*c.tau), 1e6/(2*c.tau)*0.003)
	}
}

// TestChapter5: the chain of TestPoisson of Chapter 5, 100 000 steps of width 4 from 12.
func TestChapter5(t *testing.T) {
	ch, _ := mcmc.Metropolis(poisson12, []float64{12}, []float64{4}, 100000, seed(1))
	x := mcmc.Column(ch, 0)
	tau, _ := TauInt(x, 5)
	near(t, "mean", Mean(x), 12.926, 5e-4)
	near(t, "tau", tau, 3.84, 0.005)
	near(t, "error", ErrMean(x, tau), 0.0312, 5e-5)
}

// TestBootstrapMean: for the mean, the bootstrap gives sigma/sqrt(N) up to the factor sqrt((N - 1)/N).
func TestBootstrapMean(t *testing.T) {
	// toys: 2000 samples of 15 normal draws; the mean of the squared bootstrap errors against (N - 1)/N sigma^2/N
	rng := seed(20)
	v := 0.0
	for range 2000 {
		x := make([]float64, 15)
		for i := range x {
			x[i] = rng.NormFloat64()
		}
		e := SD(Bootstrap(x, Mean, 200, rng))
		v += e * e / 2000
	}
	near(t, "bootstrap variance of a mean of 15", v, 14.0/15/15, 0.05*14.0/15/15)
	// the long pendulum
	m := Bootstrap(Long, Mean, 10000, seed(63))
	near(t, "mean of Long", Mean(Long), 2.0240, 5e-5)
	near(t, "SD of Long", SD(Long), 0.0529, 5e-5)
	near(t, "SD/sqrt(15)", SD(Long)/math.Sqrt(15), 0.0137, 5e-5)
	near(t, "bootstrap error of the mean", SD(m), 0.0134, 5e-5)
}

// TestMedian: the median of the 15 periods of the long pendulum and its bootstrap error and interval.
func TestMedian(t *testing.T) {
	near(t, "median", Median(Long), 2.03, 1e-12)
	b := Bootstrap(Long, Median, 10000, seed(62))
	near(t, "bootstrap error of the median", SD(b), 0.0238, 5e-5)
	near(t, "2.5 percent", Quantile(b, 0.025), 1.99, 1e-9)
	near(t, "97.5 percent", Quantile(b, 0.975), 2.07, 1e-9)
	near(t, "large-N formula", math.Sqrt(math.Pi/2)*SD(Long)/math.Sqrt(15), 0.0171, 5e-5)
}

// TestRatio: the ratio of the mean periods of the two pendulums, by the bootstrap and by propagation.
func TestRatio(t *testing.T) {
	near(t, "mean of Short", Mean(Short), 0.9967, 5e-5)
	near(t, "SD of Short", SD(Short), 0.0405, 5e-5)
	near(t, "ratio", Ratio(Long, Short), 2.0308, 5e-5)
	b := BootPairs(Long, Short, Ratio, 10000, seed(64))
	near(t, "bootstrap error of the ratio", SD(b), 0.0247, 5e-5)
	near(t, "propagated error", PropRatio(Long, Short), 0.0253, 5e-5)
	near(t, "2.5 percent", Quantile(b, 0.025), 1.984, 5e-4)
	near(t, "97.5 percent", Quantile(b, 0.975), 2.080, 5e-4)
}
