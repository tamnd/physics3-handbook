// The runs of part 2: the jackknife of the periods, the three failures of resampling, the thinning of a chain, and
// the simulated readings of the lab, a phone that swings as a pendulum.
package main

import (
	"math"
	"math/rand/v2"
)

// Gyro returns the readings of the gyroscope of a phone that swings as a pendulum of length L, with the times of the
// readings: rate readings a second for dur seconds. The amplitude a0, in radians, decays as exp(-t/taud), and a
// swing of amplitude a has the angular frequency sqrt(g/L)/(1 + a^2/16). Each reading is the rate of turn plus the
// offset bias and Gaussian noise of width noise, in rad/s.
func Gyro(L, g, a0, taud, noise, bias, rate, dur float64, rng *rand.Rand) (ts, w []float64) {
	om0 := math.Sqrt(g / L)
	amp := func(t float64) float64 { return a0 * math.Exp(-t/taud) }
	dt := 1 / rate
	n := int(math.Round(dur * rate))
	ts, w = make([]float64, n), make([]float64, n)
	ph := 1.0
	for i := range ts {
		t := float64(i) * dt
		a := amp(t)
		ts[i] = t
		w[i] = -a/taud*math.Sin(ph) + a*om0/(1+a*a/16)*math.Cos(ph) + bias + noise*rng.NormFloat64()
		am := amp(t + dt/2)
		ph += om0 / (1 + am*am/16) * dt
	}
	return ts, w
}

// The numbers of the lab: L = 0.800 m, g = 9.81 m/s^2, the amplitude 0.15 rad with the decay time 400 s, 100
// readings a second for 200 s, the noise 0.002 rad/s and the offset 0.003 rad/s.
const (
	labL, labG, labA0, labTau, labNoise, labBias, labRate, labDur = 0.800, 9.81, 0.15, 400, 0.002, 0.003, 100, 200
)

// Swings returns the amplitude of each swing between two crossings: the largest reading after the mean of w is
// subtracted, over the angular frequency 2 pi/T of the mean period T.
func Swings(ts, w, c []float64) []float64 {
	m := Mean(w)
	om := 2 * math.Pi * float64(len(c)-1) / (c[len(c)-1] - c[0])
	a := make([]float64, len(c)-1)
	j := 0
	for i := range a {
		for j < len(ts) && ts[j] <= c[i] {
			j++
		}
		for ; j < len(ts) && ts[j] < c[i+1]; j++ {
			a[i] = math.Max(a[i], (w[j]-m)/om)
		}
	}
	return a
}

// tFactor is the 97.5 percent point of Student's t for n - 1 degrees of freedom, for the sizes of the table.
var tFactor = map[int]float64{3: 4.303, 5: 2.776, 10: 2.262, 15: 2.145, 30: 2.045}

func part2(out, head string, rng func(uint64) *rand.Rand, nb int, x []float64, sum *Summary) error {
	// The jackknife of the long pendulum: the mean, the variance with 1/N, g and the median, and the ratio.
	varN := func(v []float64) float64 { s := SD(v); n := float64(len(v)); return s * s * (n - 1) / n }
	gOf := func(v []float64) float64 { return 4 * math.Pi * math.Pi * 1.00 / (Mean(v) * Mean(v)) }
	loo, _, eMean := Jackknife(Long, Mean)
	_, vJ, _ := Jackknife(Long, varN)
	_, gJ, eG := Jackknife(Long, gOf)
	_, medJ, eMed := Jackknife(Long, Median)
	rJ, eR := JackPairs(Long, Short, Ratio)
	n := float64(len(Long))
	sT := SD(Long) / math.Sqrt(n)
	sum.Jackknife = map[string]float64{
		"mean_error": round(eMean, 6), "var_n": round(varN(Long), 7), "var_n_corrected": round(vJ, 7),
		"s2": round(SD(Long)*SD(Long), 7), "g": round(gOf(Long), 4), "g_bias": round(gOf(Long)-gJ, 5),
		"g_bias_formula": round(3*gOf(Long)*sT*sT/(Mean(Long)*Mean(Long)), 5), "g_error": round(eG, 4),
		"g_prop": round(2*gOf(Long)*sT/Mean(Long), 4), "median_corrected": round(medJ, 3),
		"median_error": round(eMed, 4), "ratio_corrected": round(rJ, 4), "ratio_bias": round(Ratio(Long, Short)-rJ, 5),
		"ratio_error": round(eR, 5),
	}
	var t table
	t.row("i,period,jackknife_mean")
	for i := range Long {
		t.row("%d,%.2f,%.5f", i+1, Long[i], loo[i])
	}
	if err := write(out, "jack-values.csv", head, &t); err != nil {
		return err
	}

	// The bootstrap of the largest of 50 readings drawn evenly between 0 and 1.
	r := rng(71)
	u := make([]float64, 50)
	for i := range u {
		u[i] = r.Float64()
	}
	bmax := Bootstrap(u, Max, nb, rng(72))
	top := 0
	for _, v := range bmax {
		if v == Max(u) {
			top++
		}
	}
	sum.Failures = map[string]float64{
		"max": round(Max(u), 4), "max_top": float64(top), "max_boot_sd": round(SD(bmax), 4),
		"max_true_sd": round(math.Sqrt(50.0/(51*51*52)), 4), "max_true_mean": round(50.0/51, 4),
	}
	t = table{}
	t.row("lo,count")
	for k := range 50 {
		lo := 0.9 + 0.002*float64(k)
		c := 0
		for _, v := range bmax {
			if v >= lo && v < lo+0.002 {
				c++
			}
		}
		t.row("%.3f,%d", lo, c)
	}
	if err := write(out, "boot-max.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("reading")
	for _, v := range u {
		t.row("%.5f", v)
	}
	if err := write(out, "uniform.csv", head, &t); err != nil {
		return err
	}

	// The block bootstrap of an AR(1) chain of 16 384 steps against the error from blocks.
	ch := AR1(1<<14, 0.9, rng(74))
	t = table{}
	t.row("b,block_boot,blocks,exact")
	for k := 0; k <= 10; k++ {
		b := 1 << k
		t.row("%d,%.5f,%.5f,%.5f", b, SD(BlockBoot(ch, b, Mean, 2000, rng(75))), Blocks(ch, b),
			math.Sqrt(BlockAR1(0.9, b)/float64(len(ch))))
	}
	if err := write(out, "block-boot.csv", head, &t); err != nil {
		return err
	}
	sum.Failures["chain_exact"] = round(math.Sqrt(BlockAR1(0.9, len(ch))/float64(len(ch))), 4)

	// The coverage of the 95 percent intervals for the mean of n normal readings, over 4000 samples.
	t = table{}
	t.row("n,percentile,normal,student")
	for _, m := range []int{3, 5, 10, 15, 30} {
		r := rng(73)
		var hp, hn, ht int
		const toys = 4000
		for range toys {
			v := make([]float64, m)
			for i := range v {
				v[i] = r.NormFloat64()
			}
			b := Bootstrap(v, Mean, 1000, r)
			if Quantile(b, 0.025) < 0 && 0 < Quantile(b, 0.975) {
				hp++
			}
			se := SD(v) / math.Sqrt(float64(m))
			if math.Abs(Mean(v)) < 1.96*se {
				hn++
			}
			if math.Abs(Mean(v)) < tFactor[m]*se {
				ht++
			}
		}
		t.row("%d,%.4f,%.4f,%.4f", m, float64(hp)/toys, float64(hn)/toys, float64(ht)/toys)
	}
	if err := write(out, "coverage.csv", head, &t); err != nil {
		return err
	}

	// Thinning: every k-th point of the AR(1) chain of 2^20 steps.
	t = table{}
	t.row("k,points,tau,error,exact")
	for _, k := range []int{1, 10, 100} {
		var y []float64
		for i := 0; i < len(x); i += k {
			y = append(y, x[i])
		}
		tau, _ := TauInt(y, 5)
		ph := math.Pow(0.9, float64(k))
		t.row("%d,%d,%.3f,%.5f,%.5f", k, len(y), tau, ErrMean(y, tau), math.Sqrt(2*TauAR1(ph)/float64(len(y))))
	}
	if err := write(out, "thin.csv", head, &t); err != nil {
		return err
	}

	// The lab: the readings of the gyroscope, the crossings and the periods, and the errors of the mean period.
	ts, w := Gyro(labL, labG, labA0, labTau, labNoise, labBias, labRate, labDur, rng(80))
	c := Crossings(ts, w, 0.9)
	T := Diffs(c)
	a := Swings(ts, w, c)
	np := float64(len(T))
	a2 := 0.0
	for _, v := range a {
		a2 += v * v / np
	}
	t0 := Mean(T) / (1 + a2/16)
	var runs []float64
	for k := range 400 {
		ts, w := Gyro(labL, labG, labA0, labTau, labNoise, labBias, labRate, labDur, rng(1000+uint64(k)))
		p := Diffs(Crossings(ts, w, 0.9))
		runs = append(runs, Mean(p[:min(len(p), len(T))]))
	}
	rho := Autocorr(T, 2)
	sum.Lab = map[string]float64{
		"periods": np, "mean": round(Mean(T), 6), "sd": round(SD(T), 5), "rho1": round(rho[1], 3),
		"naive": round(SD(T)/math.Sqrt(np), 6), "boot": round(SD(Bootstrap(T, Mean, nb, rng(81))), 6),
		"ends": round(SD(T)/np, 7), "runs": round(SD(runs), 7), "first20": round(Mean(T[:20]), 5),
		"last20": round(Mean(T[len(T)-20:]), 5), "amp_first": round(a[0], 3), "amp_last": round(a[len(a)-1], 3),
		"amp2": round(a2, 5), "t0": round(t0, 6), "t0_exact": round(2*math.Pi*math.Sqrt(labL/labG), 6),
		"g_simple": round(4*math.Pi*math.Pi*labL/(Mean(T)*Mean(T)), 4), "g": round(4*math.Pi*math.Pi*labL/(t0*t0), 4),
	}
	t = table{}
	t.row("t,w")
	for i := range ts {
		if ts[i] > 6+1e-9 {
			break
		}
		t.row("%.2f,%.5f", ts[i], w[i])
	}
	if err := write(out, "lab-trace.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("i,crossing,period,amplitude")
	t.row("0,%.4f,,", c[0])
	for i := range T {
		t.row("%d,%.4f,%.5f,%.4f", i+1, c[i+1], T[i], a[i])
	}
	if err := write(out, "lab-periods.csv", head, &t); err != nil {
		return err
	}
	t = table{}
	t.row("b,blocks")
	for _, b := range []int{1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 22, 27, 36} {
		t.row("%d,%.7f", b, Blocks(T, b))
	}
	return write(out, "lab-blocks.csv", head, &t)
}
