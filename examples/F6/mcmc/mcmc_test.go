// The tests of F6 Chapter 5, part 1. Each sampler is first tested on a target whose answer is known exactly
// (a gamma density, a normal density, a finite space), then on the posteriors of Chapter 4 from the
// Hubble diagram of DES-SN5YR, against the grid of Chapter 4 or the weighted means of the data. Each chain has
// its own seed, so the numbers that the text prints come out the same at each run.
package mcmc

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/likelihood"
	"github.com/tamnd/physics3-handbook/examples/F6/posterior"
)

const extract = "../../../data/F6/des-sn5yr/extract/hd.csv"

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8g, want %.8g within %.2g", name, got, want, tol)
	}
}

func seed(k uint64) *rand.Rand { return rand.New(rand.NewPCG(2026, k)) }

// The flat posterior of 12 counts, mu^12 e^-mu/12!, has the mean 13, the standard deviation
// sqrt(13) = 3.606 and the median 12.668 (Chapter 4).
func poisson12(x []float64) float64 {
	if x[0] <= 0 {
		return math.Inf(-1)
	}
	return likelihood.LogPoisson(12, x[0])
}

// TestPoisson: a chain of 100 000 steps of width 4 from mu = 12.
func TestPoisson(t *testing.T) {
	ch, acc := Metropolis(poisson12, []float64{12}, []float64{4}, 100000, seed(1))
	m, sd := Mean(ch)[0], SD(ch, 0)
	near(t, "mean against 13", m, 13, 0.15)
	near(t, "sd against sqrt 13", sd, math.Sqrt(13), 0.1)
	near(t, "mean", m, 12.926, 0.0005)
	near(t, "sd", sd, 3.557, 0.0005)
	near(t, "median", Quantile(Column(ch, 0), 0.5), 12.635, 0.0005)
	near(t, "acceptance", float64(acc)/1e5, 0.667, 0.0005)
	// shorter chains from the same seed
	c1, _ := Metropolis(poisson12, []float64{12}, []float64{4}, 1000, seed(1))
	near(t, "mean of 1000", Mean(c1)[0], 12.315, 0.0005)
	c2, _ := Metropolis(poisson12, []float64{12}, []float64{4}, 10000, seed(1))
	near(t, "mean of 10000", Mean(c2)[0], 12.894, 0.0005)
	// a refused step repeats the point: the second and third points are equal
	if ch[1][0] != ch[2][0] {
		t.Errorf("steps 2 and 3: %g and %g, want a refusal", ch[1][0], ch[2][0])
	}
	near(t, "step 1", ch[0][0], 10.658, 0.0005)
	near(t, "step 2", ch[1][0], 8.004, 0.0005)
}

// TestHastings: the proposal mu*exp(0.5 N) needs the factor y/mu. Without it the chain samples
// p(mu)/mu, the posterior of the prior flat in ln mu, mu^11 e^-mu/11!, with the mean 12.
func TestHastings(t *testing.T) {
	lp := func(mu float64) float64 { return likelihood.LogPoisson(12, mu) }
	for _, c := range []struct {
		h          bool
		exact, got float64
	}{{true, 13, 13.005}, {false, 12, 12.031}} {
		ch, _ := MetropolisLog(lp, 12, 0.5, 100000, c.h, seed(2))
		m := 0.0
		for _, v := range ch {
			m += v
		}
		m /= float64(len(ch))
		near(t, "mean against the exact", m, c.exact, 0.15)
		near(t, "mean", m, c.got, 0.0005)
	}
}

// TestKernel: three states with the target (0.5, 0.3, 0.2), each proposing one of the other two
// with probability 1/2. The kernel satisfies detailed balance, keeps the target, and brings a
// chain that starts in state 3 to the target.
func TestKernel(t *testing.T) {
	pi := []float64{0.5, 0.3, 0.2}
	q := [][]float64{{0, 0.5, 0.5}, {0.5, 0, 0.5}, {0.5, 0.5, 0}}
	p := Kernel(pi, q)
	want := [][]float64{{0.5, 0.3, 0.2}, {0.5, 1.0 / 6, 1.0 / 3}, {0.5, 0.5, 0}}
	for i := range p {
		for j := range p[i] {
			near(t, "P", p[i][j], want[i][j], 1e-15)
			near(t, "detailed balance", pi[i]*p[i][j], pi[j]*p[j][i], 1e-15)
		}
	}
	g := Step(pi, p)
	for i := range g {
		near(t, "stationary", g[i], pi[i], 1e-15)
	}
	f := []float64{0, 0, 1}
	f = Step(f, p)
	near(t, "after 1 step", f[1], 0.5, 1e-15)
	f = Step(f, p)
	near(t, "after 2 steps", f[1], 0.23333, 1e-5)
	for n := 3; n <= 10; n++ {
		f = Step(f, p)
	}
	near(t, "after 10 steps", f[1], 0.3, 1e-4)
	near(t, "after 10 steps", f[2], 0.2, 1e-4)
}

// The steps of the chains on the supernovae: 2.38/sqrt(2) times the standard deviations of the
// grid of Chapter 4, 0.0082 for delta and 0.027 for q0.
var snStep = []float64{0.0082 * 2.38 / math.Sqrt2, 0.027 * 2.38 / math.Sqrt2}

// TestSN: the chain on the posterior of Chapter 4 agrees with its grid: delta = 0.0317 +- 0.0082,
// q0 = -0.449 +- 0.027, correlation 0.835.
func TestSN(t *testing.T) {
	sn, err := posterior.ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	lp := SNPost(sn)
	ch, acc := Metropolis(lp, []float64{0.0317, -0.449}, snStep, 100000, seed(4))
	m := Mean(ch)
	near(t, "delta against the grid", m[0], 0.0317, 0.0005)
	near(t, "q0 against the grid", m[1], -0.449, 0.002)
	near(t, "sd delta against the grid", SD(ch, 0), 0.0082, 0.0003)
	near(t, "sd q0 against the grid", SD(ch, 1), 0.027, 0.001)
	near(t, "r against the grid", Corr(ch, 0, 1), 0.835, 0.01)
	near(t, "delta", m[0], 0.03174, 0.000005)
	near(t, "sd delta", SD(ch, 0), 0.00824, 0.000005)
	near(t, "q0", m[1], -0.4488, 0.00005)
	near(t, "sd q0", SD(ch, 1), 0.0269, 0.00005)
	near(t, "r", Corr(ch, 0, 1), 0.837, 0.0005)
	near(t, "acceptance", float64(acc)/1e5, 0.214, 0.0005)
	// too timid and too bold: the step times 1/20 and times 20
	for _, c := range []struct{ scale, acc float64 }{{0.05, 0.927}, {20, 0.0009}} {
		st := []float64{snStep[0] * c.scale, snStep[1] * c.scale}
		_, a := Metropolis(lp, []float64{0.0317, -0.449}, st, 20000, seed(4))
		near(t, "acceptance", float64(a)/20000, c.acc, 0.0005)
	}
}

// TestBurnIn: from delta = 0.3 and q0 = 0.5, far outside the posterior, the chain first comes
// within two standard deviations of the mean of both parameters at step 94.
func TestBurnIn(t *testing.T) {
	sn, _ := posterior.ReadSN(extract, 0.5)
	lp := SNPost(sn)
	near(t, "ln p at the start, less ln p at the mode", lp([]float64{0.3, 0.5})-lp([]float64{0.0317, -0.449}), -460.66, 0.005)
	ch, _ := Metropolis(lp, []float64{0.3, 0.5}, snStep, 5000, seed(5))
	first := 0
	for i, p := range ch {
		if math.Abs(p[0]-0.0317) < 2*0.0082 && math.Abs(p[1]+0.449) < 2*0.027 {
			first = i + 1
			break
		}
	}
	if first != 94 {
		t.Errorf("first step inside: %d, want 94", first)
	}
	m := Mean(ch[1000:])
	near(t, "delta after the burn-in", m[0], 0.0317, 0.002)
	// from delta = -0.2 and q0 = -1.5 it takes 66 steps
	near(t, "ln p at the second start", lp([]float64{-0.2, -1.5})-lp([]float64{0.0317, -0.449}), -1302.34, 0.005)
	ch2, _ := Metropolis(lp, []float64{-0.2, -1.5}, snStep, 1000, seed(9))
	for i, p := range ch2 {
		if math.Abs(p[0]-0.0317) < 2*0.0082 && math.Abs(p[1]+0.449) < 2*0.027 {
			if i+1 != 66 {
				t.Errorf("first step inside from the second start: %d, want 66", i+1)
			}
			break
		}
	}
}

// TestAccept: on a standard normal target the acceptance rate of a Gaussian step of width s is
// (2/pi) arctan(2/s), and the mean squared jump is largest near s = 2.4.
func TestAccept(t *testing.T) {
	near(t, "a(2.4)", Accept(2.4), 0.442, 0.0005)
	near(t, "a(2)", Accept(2), 0.5, 1e-15)
	best, sbest := 0.0, 0.0
	for _, s := range []float64{0.1, 0.3, 1, 2, 2.4, 3, 5, 10, 30} {
		ch, acc := Metropolis(Gauss(0), []float64{0, 0}, []float64{s, 0}, 200000, seed(6))
		near(t, "acceptance", float64(acc)/2e5, Accept(s), 0.004)
		if j := Jump(ch, 0); j > best {
			best, sbest = j, s
		}
	}
	if sbest != 2.4 {
		t.Errorf("largest jump at s = %g, want 2.4", sbest)
	}
	near(t, "largest jump", best, 0.743, 0.0005)
	// in d dimensions with the step 2.38/sqrt(d) the rate falls toward 0.234
	for _, c := range []struct {
		d   int
		acc float64
	}{{2, 0.355}, {5, 0.290}, {20, 0.247}, {100, 0.238}} {
		st := make([]float64, c.d)
		for i := range st {
			st[i] = 2.38 / math.Sqrt(float64(c.d))
		}
		_, acc := Metropolis(Gauss(0), make([]float64, c.d), st, 100000, seed(7))
		near(t, "acceptance in d dimensions", float64(acc)/1e5, c.acc, 0.0005)
	}
}

// TestBins: 20 offsets, one for each bin of 47 or 48 supernovae below z = 0.5, about the curve of
// Chapter 4. Each posterior is a Gaussian about the weighted mean of its bin; a chain of 100 000
// steps finds all 20 means within 0.1 of a standard deviation.
func TestBins(t *testing.T) {
	sn, _ := posterior.ReadSN(extract, 0.5)
	r, u, _ := Bins(sn, 20, 0.0317, -0.449)
	st := make([]float64, 20)
	ex, sd := make([]float64, 20), make([]float64, 20)
	for b := range r {
		ex[b], sd[b] = Weighted(r[b], u[b])
		st[b] = 2.38 / math.Sqrt(20) * sd[b]
	}
	near(t, "first bin", ex[0], 0.0008, 0.00005)
	near(t, "sd of the first bin", sd[0], 0.0179, 0.00005)
	ch, acc := Metropolis(BinPost(r, u), make([]float64, 20), st, 100000, seed(8))
	cm := Mean(ch[5000:])
	worst := 0.0
	for b := range r {
		worst = math.Max(worst, math.Abs(cm[b]-ex[b])/sd[b])
		near(t, "sd of a bin", SD(ch[5000:], b), sd[b], 0.05*sd[b])
	}
	near(t, "worst mean, in standard deviations", worst, 0.0554, 0.00005)
	near(t, "acceptance", float64(acc)/1e5, 0.2479, 0.00005)
}

// TestStretch: on a normal density with correlation 0.9, and on the posterior of Chapter 4, the
// ensemble of 32 walkers finds the means, standard deviations and correlation.
func TestStretch(t *testing.T) {
	r := seed(30)
	w := make([][]float64, 32)
	for i := range w {
		w[i] = []float64{r.NormFloat64() * 0.1, r.NormFloat64() * 0.1}
	}
	sw, _ := Stretch(Gauss(0.9), w, 4000, 2, seed(31))
	p := Flatten(sw, 400)
	near(t, "mean x", Mean(p)[0], 0, 0.06)
	near(t, "mean y", Mean(p)[1], 0, 0.06)
	near(t, "sd x", SD(p, 0), 1, 0.05)
	near(t, "r", Corr(p, 0, 1), 0.9, 0.01)
	sn, _ := posterior.ReadSN(extract, 0.5)
	w2 := make([][]float64, 32)
	for i := range w2 {
		w2[i] = []float64{0.03 + 0.01*r.NormFloat64(), -0.45 + 0.03*r.NormFloat64()}
	}
	s2, _ := Stretch(SNPost(sn), w2, 3000, 2, seed(12))
	p2 := Flatten(s2, 300)
	near(t, "delta", Mean(p2)[0], 0.0317, 0.0005)
	near(t, "q0", Mean(p2)[1], -0.449, 0.002)
	near(t, "r", Corr(p2, 0, 1), 0.835, 0.01)
}

// TestJerk: with the jerk free the valley of q0 and j0 is long and thin. The ensemble of 32 walkers
// and 2000 sweeps, 64 000 evaluations, against chains of the Metropolis algorithm with 64 000 steps
// along the axes. The mean squared jump of j0 for each evaluation of the posterior measures the speed.
func TestJerk(t *testing.T) {
	sn, _ := posterior.ReadSN(extract, 0.5)
	lp := Jerk(sn)
	near(t, "MuJ with j0 = 1 is Mu70", MuJ(0.3, -0.5, 1), posterior.Mu70(0.3, -0.5), 1e-12)
	r := seed(20)
	w := make([][]float64, 32)
	for i := range w {
		w[i] = []float64{0.03 + 0.01*r.NormFloat64(), -0.45 + 0.03*r.NormFloat64(), 1 + 0.1*r.NormFloat64()}
	}
	sw, acc := Stretch(lp, w, 2000, 2, seed(21))
	p := Flatten(sw, 250)
	m := Mean(p)
	near(t, "delta", m[0], 0.0507, 0.00005)
	near(t, "sd delta", SD(p, 0), 0.0114, 0.00005)
	near(t, "q0", m[1], -0.1487, 0.00005)
	near(t, "sd q0", SD(p, 1), 0.1286, 0.00005)
	near(t, "j0", m[2], -1.0757, 0.00005)
	near(t, "sd j0", SD(p, 2), 0.7783, 0.00005)
	near(t, "r(q0, j0)", Corr(p, 1, 2), -0.9601, 0.00005)
	near(t, "acceptance", float64(acc)/64000, 0.6383, 0.00005)
	jump := 0.0
	for s := 251; s < len(sw); s++ {
		for k := range sw[s] {
			d := sw[s][k][2] - sw[s-1][k][2]
			jump += d * d
		}
	}
	jump /= float64((len(sw) - 251) * 32)
	near(t, "jump of j0 for each evaluation, ensemble", jump, 0.0675, 0.00005)
	sd := []float64{SD(p, 0), SD(p, 1), SD(p, 2)}
	for _, c := range []struct{ scale, acc, jump float64 }{{0.05, 0.7919, 0.0021}, {0.2, 0.3903, 0.0127},
		{0.4, 0.1904, 0.0199}, {1, 0.0481, 0.0205}} {
		st := make([]float64, 3)
		for i := range st {
			st[i] = sd[i] * c.scale * 2.38 / math.Sqrt(3)
		}
		ch, a := Metropolis(lp, m, st, 64000, seed(22))
		near(t, "acceptance", float64(a)/64000, c.acc, 0.00005)
		near(t, "jump of j0, Metropolis", Jump(ch, 2), c.jump, 0.00005)
	}
}
