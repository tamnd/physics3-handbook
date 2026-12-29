package main

import (
	"fmt"
	"math"
	"math/rand/v2"
)

// part2 writes the data of the figures of Hamiltonian Monte Carlo, of the convergence test and of the lab:
// the acceptance rate and the energy error against the leapfrog step on the normal target with the
// correlation 0.9, four trajectories on it, the profile chi-square and four chains of the damped sine, and
// four ensembles on flat Lambda-CDM from the nodes of the Hubble diagram, with the fit to the uncertainties
// alone beside it.
func part2(sum *Summary, out, head string, rng func(uint64) *rand.Rand, hd, nodes, nodesCov string) error {
	sum.HMC, sum.Ring, sum.Lab = map[string]float64{}, map[string]float64{}, map[string]float64{}

	// The leapfrog step on the normal target, with the trajectory time near 3.
	g, gg := Gauss(0.9), GaussGrad(0.9)
	var t table
	t.row("eps,l,rate,mean_abs_dH")
	for _, eps := range []float64{0.1, 0.2, 0.3, 0.4, 0.5, 0.55, 0.6, 0.62, 0.63, 0.64, 0.65, 0.7} {
		l := int(math.Round(3 / eps))
		_, acc, dh := HMC(g, gg, []float64{0, 0}, []float64{1, 1}, eps, l, 20000, rng(60))
		a := 0.0
		for _, v := range dh {
			a += math.Abs(v)
		}
		t.row("%g,%d,%.4f,%.4g", eps, l, float64(acc)/20000, a/20000)
		if eps == 0.3 {
			sum.HMC["rate_0.3"], sum.HMC["mean_abs_dH_0.3"] = round(float64(acc)/20000, 4), round(a/20000, 4)
		}
	}
	if err := write(out, "hmc-eps.csv", head, &t); err != nil {
		return err
	}
	// Four trajectories of 15 steps of 0.2 from (-1.5, -1.2), each from the end of the one before.
	tr := rng(66)
	x := []float64{-1.5, -1.2}
	t = table{}
	t.row("trajectory,step,x,y")
	for k := 1; k <= 4; k++ {
		p := []float64{tr.NormFloat64(), tr.NormFloat64()}
		path := Trajectory(gg, x, p, []float64{1, 1}, 0.2, 15)
		for s, q := range path {
			t.row("%d,%d,%.4f,%.4f", k, s, q[0], q[1])
		}
		x = path[len(path)-1]
	}
	if err := write(out, "hmc-path.csv", head, &t); err != nil {
		return err
	}

	// The damped sine: the profile chi-square, and four chains from f = 1.5, 2.5, 3.5 and 4.5 Hz.
	rd := RingData()
	t = table{}
	t.row("f,chi2,A")
	for k := 0; k <= 1200; k++ {
		f := 0.5 + 0.005*float64(k)
		c, a := RingProfile(rd, f)
		t.row("%.3f,%.3f,%.4f", f, c, a)
	}
	if err := write(out, "ring-profile.csv", head, &t); err != nil {
		return err
	}
	lp := RingPost(rd)
	var chains [][][]float64
	for c, f0 := range []float64{1.5, 2.5, 3.5, 4.5} {
		ch, acc := Metropolis(lp, []float64{0.5, f0}, []float64{0.035, 0.0084}, 20000, rng(uint64(70+c)))
		chains = append(chains, ch)
		m := Mean(ch[2000:])
		key := fmt.Sprintf("start_%g_", f0)
		sum.Ring[key+"A"], sum.Ring[key+"f"] = round(m[0], 4), round(m[1], 4)
		sum.Ring[key+"acceptance"] = round(float64(acc)/20000, 4)
	}
	var kept [][][]float64
	for _, ch := range chains {
		kept = append(kept, ch[2000:])
	}
	sum.Ring["rhat_A"], sum.Ring["rhat_f"] = round(RHat(kept, 0), 2), round(RHat(kept, 1), 2)
	t = table{}
	t.row("step,f_1.5,f_2.5,f_3.5,f_4.5")
	for i := 0; i < 20000; i += 10 {
		t.row("%d,%.4f,%.4f,%.4f,%.4f", i+1, chains[0][i][1], chains[1][i][1], chains[2][i][1], chains[3][i][1])
	}
	if err := write(out, "ring-traces.csv", head, &t); err != nil {
		return err
	}

	// The lab: four ensembles of 32 walkers for 2000 sweeps, from four small clouds apart, without the first
	// 500 sweeps.
	nd, err := ReadNodes(nodes, nodesCov)
	if err != nil {
		return err
	}
	post, err := LabPost(nd)
	if err != nil {
		return err
	}
	var ens [][][]float64
	var all [][]float64
	t = table{}
	t.row("om,H0")
	for e := range 4 {
		r := rng(uint64(90 + e))
		w := make([][]float64, 32)
		for k := range w {
			w[k] = []float64{0.2 + 0.1*float64(e) + 0.02*r.NormFloat64(), 66 + 3*float64(e) + 0.5*r.NormFloat64(),
				-19.25 + 0.01*r.NormFloat64()}
		}
		sw, _ := Stretch(post, w, 2000, 2, r)
		pts := Flatten(sw, 500)
		ens = append(ens, pts)
		all = append(all, pts...)
		if e == 0 {
			for s := 500; s < 2000; s += 20 {
				for _, p := range sw[s] {
					t.row("%.4f,%.3f", p[0], p[1])
				}
			}
		}
	}
	if err := write(out, "lab-points.csv", head, &t); err != nil {
		return err
	}
	m := Mean(all)
	for i, name := range []string{"om", "H0", "M"} {
		sum.Lab[name], sum.Lab["sd_"+name] = round(m[i], 4), round(SD(all, i), 4)
		sum.Lab["rhat_"+name] = round(RHat(ens, i), 4)
	}
	sum.Lab["r_om_H0"] = round(Corr(all, 0, 1), 3)
	pm := (m[2] - MSH0ES) / USH0ES
	sum.Lab["chi2"] = round(-2*post(m)-pm*pm, 2)
	sum.Lab["nodes"] = float64(len(nd.Z))
	// The same fit to all the supernovae with their uncertainties alone.
	all1, err := ReadHD(hd)
	if err != nil {
		return err
	}
	r := rng(95)
	w := make([][]float64, 32)
	for k := range w {
		w[k] = []float64{0.35 + 0.02*r.NormFloat64(), 71 + 0.5*r.NormFloat64(), -19.25 + 0.01*r.NormFloat64()}
	}
	sw, _ := Stretch(DiagPost(all1), w, 1000, 2, r)
	pts := Flatten(sw, 250)
	dm := Mean(pts)
	sum.Lab["diag_om"], sum.Lab["diag_sd_om"] = round(dm[0], 4), round(SD(pts, 0), 4)
	sum.Lab["diag_H0"], sum.Lab["diag_sd_H0"] = round(dm[1], 3), round(SD(pts, 1), 3)
	sum.Lab["diag_supernovae"] = float64(len(all1.Z))
	return nil
}
