// Command mcmc samples posteriors by Markov chains, and writes the data for F6, Chapter 5:
//
//	go run ./F6/mcmc -out F6/mcmc/out
//
// It runs the Metropolis algorithm on the posterior of a Poisson mean from 12 counts, with and without the
// Hastings factor of a proposal that is not symmetric, and on the posterior of the offset delta and the
// deceleration q0 of the supernovae of DES-SN5YR below z = 0.5, with three step sizes and from two starts far
// away. It measures the acceptance rate on a normal target against (2/pi) arctan(2/s) and in up to 100
// dimensions, samples the offsets of 20 bins of supernovae at once, and compares the stretch move of an ensemble
// of walkers with the Metropolis algorithm in the long valley of q0 and the jerk j0. A normal target with the
// correlation 0.9 tests both samplers. It also runs Hamiltonian Monte Carlo on that target with leapfrog
// steps up to the limit of stability, four Metropolis chains on the damped sine of Chapter 3 from four
// frequencies, with R-hat, and four ensembles on flat Lambda-CDM from the Hubble diagram compressed with its
// full covariance, beside the fit to the uncertainties alone. Each run has its own seed, rand.NewPCG(seed, k).
package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
)

// Summary is the content of summary.json.
type Summary struct {
	Seed       uint64             `json:"seed"`
	Supernovae int                `json:"supernovae"`
	Poisson    map[string]float64 `json:"poisson"`
	SN         map[string]float64 `json:"sn"`
	BurnIn     map[string]int     `json:"burn_in"`
	Bins       map[string]float64 `json:"bins"`
	Jerk       map[string]float64 `json:"jerk"`
	Gauss      map[string]float64 `json:"gauss"`
	HMC        map[string]float64 `json:"hmc"`
	Ring       map[string]float64 `json:"ring"`
	Lab        map[string]float64 `json:"lab"`
}

// Origin is the mean of the posterior of Chapter 4, and SNSd its standard deviations.
var (
	Origin = []float64{0.0317, -0.449}
	SNSd   = []float64{0.0082, 0.027}
)

type table struct {
	b strings.Builder
}

func (t *table) row(format string, a ...any) { fmt.Fprintf(&t.b, format+"\n", a...) }

func write(dir, name, head string, t *table) error {
	return os.WriteFile(filepath.Join(dir, name), []byte(head+t.b.String()), 0o644)
}

func round(v float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(v*p) / p
}

// Inside returns the first step, counted from 1, at which the chain is within two standard deviations
// of the mean of Chapter 4 in both parameters, or 0.
func Inside(ch [][]float64) int {
	for i, p := range ch {
		if math.Abs(p[0]-Origin[0]) < 2*SNSd[0] && math.Abs(p[1]-Origin[1]) < 2*SNSd[1] {
			return i + 1
		}
	}
	return 0
}

// JumpSweeps returns the mean squared jump of coordinate i of the walkers from one sweep to the next,
// from sweep burn on: the jump of one evaluation of the posterior.
func JumpSweeps(sw [][][]float64, i, burn int) float64 {
	s, n := 0.0, 0
	for t := burn + 1; t < len(sw); t++ {
		for k := range sw[t] {
			d := sw[t][k][i] - sw[t-1][k][i]
			s += d * d
			n++
		}
	}
	return s / float64(n)
}

func run(args []string, stderr io.Writer) error {
	fs := flag.NewFlagSet("mcmc", flag.ContinueOnError)
	fs.SetOutput(stderr)
	out := fs.String("out", "F6/mcmc/out", "the output folder")
	data := fs.String("data", "../data/F6/des-sn5yr/extract/hd.csv", "the Hubble diagram of DES-SN5YR")
	nodes := fs.String("nodes", "../data/F6/des-sn5yr/extract/nodes.csv", "the nodes of the Hubble diagram")
	nodesCov := fs.String("nodescov", "../data/F6/des-sn5yr/extract/nodes-cov.csv", "the covariance of the nodes")
	steps := fs.Int("steps", 100000, "the steps of the main chains")
	seed := fs.Uint64("seed", 2026, "the first word of every seed")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *steps < 10000 {
		return fmt.Errorf("mcmc: need at least 10000 steps")
	}
	sn, err := ReadSN(*data, 0.5)
	if err != nil {
		return err
	}
	if len(sn) < 100 {
		return fmt.Errorf("mcmc: only %d supernovae below z = 0.5", len(sn))
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	rng := func(k uint64) *rand.Rand { return rand.New(rand.NewPCG(*seed, k)) }
	head := fmt.Sprintf("# mcmc -steps %d -seed %d\n", *steps, *seed)
	n := *steps
	sum := Summary{Seed: *seed, Supernovae: len(sn), Poisson: map[string]float64{}, SN: map[string]float64{},
		BurnIn: map[string]int{}, Bins: map[string]float64{}, Jerk: map[string]float64{}, Gauss: map[string]float64{}}

	// The Poisson mean from 12 counts: the Metropolis algorithm with the step 4, and the multiplicative
	// proposal with and without the Hastings factor.
	pois := func(x []float64) float64 { return LogPoisson(12, x[0]) }
	ch, acc := Metropolis(pois, []float64{12}, []float64{4}, n, rng(1))
	mu := Column(ch, 0)
	lp := func(m float64) float64 { return LogPoisson(12, m) }
	hy, _ := MetropolisLog(lp, 12, 0.5, n, true, rng(2))
	hn, _ := MetropolisLog(lp, 12, 0.5, n, false, rng(2))
	sum.Poisson["mean"], sum.Poisson["sd"] = round(Mean(ch)[0], 4), round(SD(ch, 0), 4)
	sum.Poisson["median"] = round(Quantile(mu, 0.5), 4)
	sum.Poisson["q16"], sum.Poisson["q84"] = round(Quantile(mu, 0.16), 4), round(Quantile(mu, 0.84), 4)
	sum.Poisson["acceptance"] = round(float64(acc)/float64(n), 4)
	sum.Poisson["mean_hastings"], sum.Poisson["mean_no_hastings"] = round(mean(hy), 4), round(mean(hn), 4)
	var t table
	t.row("mu_lo,metropolis,hastings,no_hastings")
	for b := 0; b < 80; b++ {
		lo := 0.5 * float64(b)
		t.row("%.1f,%d,%d,%d", lo, count(mu, lo, lo+0.5), count(hy, lo, lo+0.5), count(hn, lo, lo+0.5))
	}
	if err := write(*out, "poisson.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("step,mu")
	for i := range 200 {
		t.row("%d,%.4f", i+1, mu[i])
	}
	if err := write(*out, "poisson-trace.csv", head, &t); err != nil {
		return err
	}

	// The supernovae: the step 2.38/sqrt(2) times the standard deviations, times 1, 1/20 and 20.
	post := SNPost(sn)
	scales := []float64{1, 0.05, 20}
	traces := make([][][]float64, 3)
	for k, sc := range scales {
		st := []float64{SNSd[0] * 2.38 / math.Sqrt2 * sc, SNSd[1] * 2.38 / math.Sqrt2 * sc}
		m := n
		if sc != 1 {
			m = n / 5
		}
		c, a := Metropolis(post, Origin, st, m, rng(4))
		traces[k] = c[:2000]
		key := fmt.Sprintf("scale_%g_", sc)
		sum.SN[key+"acceptance"] = round(float64(a)/float64(m), 4)
		sum.SN[key+"jump_delta"] = Jump(c, 0)
		if sc == 1 {
			mm := Mean(c)
			sum.SN["delta"], sum.SN["q0"] = round(mm[0], 5), round(mm[1], 4)
			sum.SN["sd_delta"], sum.SN["sd_q0"] = round(SD(c, 0), 5), round(SD(c, 1), 4)
			sum.SN["r"] = round(Corr(c, 0, 1), 4)
			t = table{}
			t.row("delta,q0")
			for i := 0; i < len(c); i += 20 {
				t.row("%.5f,%.4f", c[i][0], c[i][1])
			}
			if err := write(*out, "sn-points.csv", head, &t); err != nil {
				return err
			}
		}
	}
	t = table{}
	t.row("step,delta_1,q0_1,delta_0.05,q0_0.05,delta_20,q0_20")
	for i := range 2000 {
		t.row("%d,%.5f,%.4f,%.5f,%.4f,%.5f,%.4f", i+1, traces[0][i][0], traces[0][i][1], traces[1][i][0],
			traces[1][i][1], traces[2][i][0], traces[2][i][1])
	}
	if err := write(*out, "traces.csv", head, &t); err != nil {
		return err
	}

	// The burn-in from two starts far from the posterior.
	base := []float64{SNSd[0] * 2.38 / math.Sqrt2, SNSd[1] * 2.38 / math.Sqrt2}
	ba, _ := Metropolis(post, []float64{0.3, 0.5}, base, 1000, rng(5))
	bb, _ := Metropolis(post, []float64{-0.2, -1.5}, base, 1000, rng(9))
	sum.BurnIn["start_a"], sum.BurnIn["start_b"] = Inside(ba), Inside(bb)
	top := post(Origin)
	t = table{}
	t.row("step,delta_a,q0_a,lnp_a,delta_b,q0_b,lnp_b")
	t.row("0,0.3,0.5,%.2f,-0.2,-1.5,%.2f", post([]float64{0.3, 0.5})-top, post([]float64{-0.2, -1.5})-top)
	for i := range 300 {
		t.row("%d,%.5f,%.4f,%.2f,%.5f,%.4f,%.2f", i+1, ba[i][0], ba[i][1], post(ba[i])-top, bb[i][0], bb[i][1],
			post(bb[i])-top)
	}
	if err := write(*out, "burnin.csv", head, &t); err != nil {
		return err
	}

	// The acceptance rate on a standard normal target, in one dimension and in d.
	t = table{}
	t.row("s,rate,formula,jump")
	for _, s := range []float64{0.1, 0.3, 1, 2, 2.4, 3, 5, 10, 30} {
		c, a := Metropolis(Gauss(0), []float64{0, 0}, []float64{s, 0}, 2*n, rng(6))
		t.row("%g,%.4f,%.4f,%.4f", s, float64(a)/float64(2*n), Accept(s), Jump(c, 0))
	}
	if err := write(*out, "accept.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("d,rate")
	for _, d := range []int{2, 5, 10, 20, 50, 100} {
		st := make([]float64, d)
		for i := range st {
			st[i] = 2.38 / math.Sqrt(float64(d))
		}
		_, a := Metropolis(Gauss(0), make([]float64, d), st, n, rng(7))
		t.row("%d,%.4f", d, float64(a)/float64(n))
	}
	if err := write(*out, "dims.csv", head, &t); err != nil {
		return err
	}

	// The offsets of 20 bins at once.
	r, u, zmid := Bins(sn, 20, Origin[0], Origin[1])
	st := make([]float64, 20)
	ex, sd := make([]float64, 20), make([]float64, 20)
	for b := range r {
		ex[b], sd[b] = Weighted(r[b], u[b])
		st[b] = 2.38 / math.Sqrt(20) * sd[b]
	}
	c, a := Metropolis(BinPost(r, u), make([]float64, 20), st, n, rng(8))
	cm := Mean(c[n/20:])
	t = table{}
	t.row("bin,z,n,exact,sd,chain,chain_sd")
	worst := 0.0
	for b := range r {
		csd := SD(c[n/20:], b)
		worst = math.Max(worst, math.Abs(cm[b]-ex[b])/sd[b])
		t.row("%d,%.4f,%d,%.5f,%.5f,%.5f,%.5f", b+1, zmid[b], len(r[b]), ex[b], sd[b], cm[b], csd)
	}
	sum.Bins["acceptance"], sum.Bins["worst"] = round(float64(a)/float64(n), 4), round(worst, 4)
	if err := write(*out, "bins.csv", head, &t); err != nil {
		return err
	}

	// The valley of q0 and j0: the ensemble against the Metropolis algorithm along the axes, for the same
	// number of evaluations.
	jp := Jerk(sn)
	wr := rng(20)
	w := make([][]float64, 32)
	for i := range w {
		w[i] = []float64{0.03 + 0.01*wr.NormFloat64(), -0.45 + 0.03*wr.NormFloat64(), 1 + 0.1*wr.NormFloat64()}
	}
	sweeps := 2000
	sw, ja := Stretch(jp, w, sweeps, 2, rng(21))
	pts := Flatten(sw, sweeps/8)
	jm := Mean(pts)
	for i, name := range []string{"delta", "q0", "j0"} {
		sum.Jerk[name], sum.Jerk["sd_"+name] = round(jm[i], 4), round(SD(pts, i), 4)
	}
	sum.Jerk["r_q0_j0"] = round(Corr(pts, 1, 2), 4)
	sum.Jerk["acceptance"] = round(float64(ja)/float64(32*sweeps), 4)
	sum.Jerk["jump_ensemble"] = round(JumpSweeps(sw, 2, sweeps/8), 4)
	t = table{}
	t.row("q0,j0")
	for s := sweeps / 8; s < sweeps; s += 10 {
		for _, p := range sw[s] {
			t.row("%.4f,%.4f", p[1], p[2])
		}
	}
	if err := write(*out, "jerk-points.csv", head, &t); err != nil {
		return err
	}
	jsd := []float64{SD(pts, 0), SD(pts, 1), SD(pts, 2)}
	t = table{}
	t.row("scale,rate,jump")
	var path [][]float64
	for _, sc := range []float64{0.05, 0.1, 0.2, 0.4, 1} {
		st := make([]float64, 3)
		for i := range st {
			st[i] = jsd[i] * sc * 2.38 / math.Sqrt(3)
		}
		c, a := Metropolis(jp, jm, st, 32*sweeps, rng(22))
		t.row("%g,%.4f,%.4f", sc, float64(a)/float64(32*sweeps), Jump(c, 2))
		if sc == 0.4 {
			path = c
		}
	}
	if err := write(*out, "jerk-mh.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("step,q0,j0,walker_q0,walker_j0")
	for i := range 2000 {
		// after the burn-in the walker 0 makes one move in each sweep, while the ensemble makes 32 evaluations
		s := sweeps/8 + i/32
		t.row("%d,%.4f,%.4f,%.4f,%.4f", i+1, path[i][1], path[i][2], sw[s][0][1], sw[s][0][2])
	}
	if err := write(*out, "jerk-path.csv", head, &t); err != nil {
		return err
	}

	// A normal target with the correlation 0.9 tests both samplers: the means, variances and covariance,
	// each with its Monte Carlo error by batch means.
	g := Gauss(0.9)
	gm, _ := Metropolis(g, []float64{0, 0}, []float64{2.38 / math.Sqrt2, 2.38 / math.Sqrt2}, 2*n, rng(40))
	moments(sum.Gauss, "metropolis_", gm[n/10:])
	gr := rng(30)
	gw := make([][]float64, 32)
	for i := range gw {
		gw[i] = []float64{0.1 * gr.NormFloat64(), 0.1 * gr.NormFloat64()}
	}
	gs, _ := Stretch(g, gw, 4000, 2, rng(31))
	var gp [][]float64 // walker by walker, so that each batch holds whole stretches of chains
	for k := range 32 {
		for s := 400; s < 4000; s++ {
			gp = append(gp, gs[s][k])
		}
	}
	moments(sum.Gauss, "ensemble_", gp)

	if err := part2(&sum, *out, head, rng, *data, *nodes, *nodesCov); err != nil {
		return err
	}

	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(js, '\n'), 0o644)
}

// moments records the means of x and y, and of x^2, y^2 and xy, with their errors by batch means of
// 50 batches.
func moments(m map[string]float64, key string, pts [][]float64) {
	cols := map[string][]float64{"x": Column(pts, 0), "y": Column(pts, 1)}
	for _, name := range []string{"xx", "yy", "xy"} {
		v := make([]float64, len(pts))
		for t, p := range pts {
			v[t] = p[int(name[0]-'x')] * p[int(name[1]-'x')]
		}
		cols[name] = v
	}
	for name, v := range cols {
		m[key+name] = round(mean(v), 4)
		m[key+name+"_err"] = round(BatchErr(v, 50), 4)
	}
}

func mean(v []float64) float64 {
	s := 0.0
	for _, x := range v {
		s += x
	}
	return s / float64(len(v))
}

func count(v []float64, lo, hi float64) int {
	k := 0
	for _, x := range v {
		if x >= lo && x < hi {
			k++
		}
	}
	return k
}

func main() {
	if err := run(os.Args[1:], os.Stderr); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
