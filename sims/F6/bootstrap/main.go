// Command bootstrap gives the errors of Monte Carlo averages, and writes the data for F6, Chapter 6:
//
//	go run ./F6/bootstrap -out F6/bootstrap/out
//
// It runs an AR(1) chain of 2^20 steps with phi = 0.9, whose integrated autocorrelation time is 9.5 exactly, and
// measures its autocorrelation, its integrated time with the window of Sokal and the error of its mean from blocks
// of 1 to 65536 steps. It runs two Metropolis chains of a million steps on the posterior of a Poisson mean from 12
// counts, one with the step 8 and one with the step 0.35, and gives the same numbers for each. It then draws
// bootstrap samples of the 15 periods of a pendulum (simulated readings) for the error of their mean and of their
// median, and of two pendulums for the error of the ratio of their mean periods. The second part takes the
// jackknife of the same periods, shows three failures of resampling (the largest of 50 readings, an autocorrelated
// chain, which needs the block bootstrap, and the intervals for a few readings), thins the AR(1) chain, and
// simulates the gyroscope of a phone that swings as a pendulum for the lab. Each run has its own seed,
// rand.NewPCG(seed, k), with the k of examples/F6/mcerr.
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
	Seed      uint64             `json:"seed"`
	AR1       map[string]float64 `json:"ar1"`
	Tuned     map[string]float64 `json:"tuned"`
	Timid     map[string]float64 `json:"timid"`
	Bootstrap map[string]float64 `json:"bootstrap"`
	Jackknife map[string]float64 `json:"jackknife"`
	Failures  map[string]float64 `json:"failures"`
	Lab       map[string]float64 `json:"lab"`
}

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

// Lags returns 0, 1, ..., 9 and then about 12 lags a decade up to kmax, for a plot on a log axis.
func Lags(kmax int) []int {
	var ks []int
	for k := 0; k < 10 && k <= kmax; k++ {
		ks = append(ks, k)
	}
	for e := 1.0; ; e += 1.0 / 12 {
		k := int(math.Round(math.Pow(10, e)))
		if k > kmax {
			break
		}
		if k > ks[len(ks)-1] {
			ks = append(ks, k)
		}
	}
	return ks
}

// chainNumbers gives the numbers of a chain for summary.json.
func chainNumbers(x []float64, acc int) map[string]float64 {
	tau, w := TauInt(x, 5)
	n := float64(len(x))
	return map[string]float64{
		"acceptance": round(float64(acc)/n, 4), "mean": round(Mean(x), 4), "sd": round(SD(x), 4),
		"tau": round(tau, 3), "window": float64(w), "error": round(ErrMean(x, tau), 5),
		"naive": round(SD(x)/math.Sqrt(n), 5), "blocks_4096": round(Blocks(x, 4096), 5),
		"effective": math.Round(n / (2 * tau)),
	}
}

func run(args []string, stderr io.Writer) error {
	fs := flag.NewFlagSet("bootstrap", flag.ContinueOnError)
	fs.SetOutput(stderr)
	out := fs.String("out", "F6/bootstrap/out", "the output folder")
	steps := fs.Int("steps", 1000000, "the steps of the two chains on the Poisson mean")
	nb := fs.Int("boot", 10000, "the bootstrap samples")
	seed := fs.Uint64("seed", 2026, "the first word of every seed")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *steps < 100000 || *nb < 1000 {
		return fmt.Errorf("bootstrap: need at least 100000 steps and 1000 bootstrap samples")
	}
	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	rng := func(k uint64) *rand.Rand { return rand.New(rand.NewPCG(*seed, k)) }
	head := fmt.Sprintf("# bootstrap -steps %d -boot %d -seed %d\n", *steps, *nb, *seed)
	sum := Summary{Seed: *seed, Bootstrap: map[string]float64{}}

	// The AR(1) chain with phi = 0.9: its autocorrelation, the running sum of the integrated time, and blocks.
	x := AR1(1<<20, 0.9, rng(1))
	n := float64(len(x))
	tau, w := TauInt(x, 5)
	sum.AR1 = map[string]float64{
		"phi": 0.9, "steps": n, "tau": round(tau, 3), "window": float64(w), "tau_exact": TauAR1(0.9),
		"tau_error": round(tau*math.Sqrt(2*float64(2*w+1)/n), 3), "mean": round(Mean(x), 5),
		"sd": round(SD(x), 4), "error": round(ErrMean(x, tau), 5), "naive": round(SD(x)/math.Sqrt(n), 6),
		"exact_error": round(math.Sqrt(2*TauAR1(0.9)/n), 5),
	}
	rho := Autocorr(x, 400)
	var t table
	t.row("k,rho,exact")
	for k := 0; k <= 60; k++ {
		t.row("%d,%.5f,%.5f", k, rho[k], math.Pow(0.9, float64(k)))
	}
	if err := write(*out, "ar1-acf.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("w,tau,exact")
	s := 0.5
	for k := 1; k <= 400; k++ {
		s += rho[k]
		t.row("%d,%.4f,%.4f", k, s, 0.5+0.9*(1-math.Pow(0.9, float64(k)))/0.1)
	}
	if err := write(*out, "ar1-window.csv", head, &t); err != nil {
		return err
	}
	// three short chains with phi = 0, 0.9 and 0.99 for the traces
	t = table{}
	t.row("step,phi0,phi0.9,phi0.99")
	a, b, c := AR1(500, 0, rng(4)), AR1(500, 0.9, rng(5)), AR1(500, 0.99, rng(6))
	for i := range a {
		t.row("%d,%.4f,%.4f,%.4f", i+1, a[i], b[i], c[i])
	}
	if err := write(*out, "ar1-traces.csv", head, &t); err != nil {
		return err
	}

	// Two chains on the posterior of 12 counts, with the step 8 and the step 0.35.
	pois := func(m float64) float64 { return LogPoisson(12, m) }
	tuned, accT := Metropolis(pois, 12, 8, *steps, rng(2))
	timid, accS := Metropolis(pois, 12, 0.35, *steps, rng(3))
	sum.Tuned, sum.Timid = chainNumbers(tuned, accT), chainNumbers(timid, accS)
	sum.Tuned["step"], sum.Timid["step"] = 8, 0.35
	t = table{}
	t.row("step,tuned,timid")
	for i := range 2000 {
		t.row("%d,%.4f,%.4f", i+1, tuned[i], timid[i])
	}
	if err := write(*out, "opening.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("n,mean_tuned,mean_timid")
	sT, sS, next := 0.0, 0.0, 100.0
	for i := range *steps {
		sT += tuned[i]
		sS += timid[i]
		if float64(i+1) >= next-1e-9 {
			t.row("%d,%.5f,%.5f", i+1, sT/float64(i+1), sS/float64(i+1))
			next = math.Round(next * math.Pow(10, 0.1))
		}
	}
	if err := write(*out, "running.csv", head, &t); err != nil {
		return err
	}
	rT, rS := Autocorr(tuned, 5000), Autocorr(timid, 5000)
	t = table{}
	t.row("k,tuned,timid")
	for _, k := range Lags(5000) {
		t.row("%d,%.5f,%.5f", k, rT[k], rS[k])
	}
	if err := write(*out, "poisson-acf.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("b,ar1,ar1_exact,tuned,timid")
	for k := 0; k <= 16; k++ {
		b := 1 << k
		t.row("%d,%.6f,%.6f,%.6f,%.6f", b, Blocks(x, b), math.Sqrt(BlockAR1(0.9, b)/n), Blocks(tuned, b),
			Blocks(timid, b))
	}
	if err := write(*out, "blocks.csv", head, &t); err != nil {
		return err
	}

	// The bootstrap of the periods: the mean and the median of the long pendulum, and the ratio of the two.
	bm := Bootstrap(Long, Mean, *nb, rng(63))
	bmed := Bootstrap(Long, Median, *nb, rng(62))
	brat := BootPairs(Long, Short, Ratio, *nb, rng(64))
	sq := math.Sqrt(float64(len(Long)))
	sum.Bootstrap = map[string]float64{
		"samples": float64(*nb), "mean": round(Mean(Long), 4), "sd": round(SD(Long), 4),
		"mean_error": round(SD(Long)/sq, 4), "mean_boot": round(SD(bm), 4), "median": Median(Long),
		"median_boot": round(SD(bmed), 4), "median_q025": round(Quantile(bmed, 0.025), 3),
		"median_q975": round(Quantile(bmed, 0.975), 3), "median_formula": round(math.Sqrt(math.Pi/2)*SD(Long)/sq, 4),
		"ratio": round(Ratio(Long, Short), 4), "ratio_boot": round(SD(brat), 4),
		"ratio_prop": round(PropRatio(Long, Short), 4), "ratio_q025": round(Quantile(brat, 0.025), 4),
		"ratio_q975": round(Quantile(brat, 0.975), 4),
	}
	counts := map[float64]int{}
	for _, v := range bmed {
		counts[math.Round(v*1000)/1000]++
	}
	t = table{}
	t.row("median,count")
	for k := 0; k <= 40; k++ {
		v := round(1.90+0.005*float64(k), 3)
		t.row("%.3f,%d", v, counts[v])
	}
	if err := write(*out, "boot-median.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("lo,ratio,mean")
	for k := range 60 {
		lo := 1.93 + 0.004*float64(k)
		nr, nm := 0, 0
		for i := range brat {
			if brat[i] >= lo && brat[i] < lo+0.004 {
				nr++
			}
			if bm[i] >= lo && bm[i] < lo+0.004 {
				nm++
			}
		}
		t.row("%.3f,%d,%d", lo, nr, nm)
	}
	if err := write(*out, "boot-hist.csv", head, &t); err != nil {
		return err
	}
	// three bootstrap samples of the long pendulum, for the drawing of the method
	t = table{}
	t.row("sample,index,period")
	r := rng(65)
	for j := 1; j <= 3; j++ {
		for range Long {
			i := r.IntN(len(Long))
			t.row("%d,%d,%.2f", j, i+1, Long[i])
		}
	}
	if err := write(*out, "resample.csv", head, &t); err != nil {
		return err
	}

	if err := part2(*out, head, rng, *nb, x, &sum); err != nil {
		return err
	}
	js, err := json.MarshalIndent(sum, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(js, '\n'), 0o644)
}

func main() {
	if err := run(os.Args[1:], os.Stderr); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
