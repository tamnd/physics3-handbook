// The tests of F6 Chapter 5, part 2: Hamiltonian Monte Carlo on targets whose answer is known, against the
// Metropolis algorithm and the ensemble; R-hat on the damped sine of Chapter 3, whose chi-square has false
// minima; and the lab, flat Lambda-CDM on the nodes of the Hubble diagram of DES-SN5YR with their covariance.
package mcmc

import (
	"fmt"
	"math"
	"testing"

	"github.com/tamnd/physics3-handbook/examples/F6/posterior"
)

const (
	nodesFile    = "../../../data/F6/des-sn5yr/extract/nodes.csv"
	nodesCovFile = "../../../data/F6/des-sn5yr/extract/nodes-cov.csv"
)

func absMean(v []float64) float64 {
	s := 0.0
	for _, x := range v {
		s += math.Abs(x)
	}
	return s / float64(len(v))
}

// region hmctest
// TestHMC: the normal target with the correlation 0.9, 20 000 trajectories of 10 leapfrog steps of 0.3.
// Nearly every trajectory is accepted, and each moves x0 far: the mean squared jump for each gradient is
// 0.282, against 0.174 for each evaluation of a tuned Metropolis chain.
func TestHMC(t *testing.T) {
	ch, acc, dh := HMC(Gauss(0.9), GaussGrad(0.9), []float64{0, 0}, []float64{1, 1}, 0.3, 10, 20000, seed(60))
	near(t, "acceptance", float64(acc)/20000, 0.9649, 0.00005)
	near(t, "mean |dH|", absMean(dh), 0.0735, 0.0005)
	near(t, "sd", SD(ch, 0), 1, 0.01)
	near(t, "correlation", Corr(ch, 0, 1), 0.9, 0.005)
	near(t, "jump per gradient", Jump(ch, 0)/11, 0.282, 0.0005)
	mh, ma := Metropolis(Gauss(0.9), []float64{0, 0}, []float64{2.38 / math.Sqrt2, 2.38 / math.Sqrt2}, 200000,
		seed(61))
	near(t, "Metropolis acceptance", float64(ma)/200000, 0.1736, 0.00005)
	near(t, "Metropolis jump", Jump(mh, 0), 0.1735, 0.0005)
}

// endregion

// TestHMCEdge: the leapfrog is stable for eps < 2 sigma_min = 2 sqrt(1 - 0.9) = 0.632 on this target. Below it
// the energy error stays small; past it the error grows along the trajectory and the chain stops moving.
func TestHMCEdge(t *testing.T) {
	want := map[float64][2]float64{0.1: {0.9991, 0.00193}, 0.4: {0.8409, 0.354}, 0.55: {0.6110, 1.25},
		0.62: {0.2680, 10.14}, 0.65: {0.0542, 270}, 0.7: {0.0261, 1317}}
	for eps, w := range want {
		l := int(math.Round(3 / eps))
		_, acc, dh := HMC(Gauss(0.9), GaussGrad(0.9), []float64{0, 0}, []float64{1, 1}, eps, l, 20000, seed(60))
		near(t, "acceptance", float64(acc)/20000, w[0], 0.00005)
		near(t, "mean |dH|", absMean(dh), w[1], 0.005*w[1])
	}
	near(t, "limit", 2*math.Sqrt(1-0.9), 0.632, 0.0005)
	// at eps = 0.6 each step turns the phase of the narrow oscillation by acos(1 - 0.36/0.2) = 2.498, and five
	// steps by 12.49, close to 4 pi: the energy error nearly cancels. Four or six steps miss it.
	near(t, "turn", math.Acos(1-0.36/0.2), 2.498, 0.0005)
	for l, w := range map[int]float64{4: 0.58135, 5: 0.93245, 6: 0.51665} {
		_, acc, _ := HMC(Gauss(0.9), GaussGrad(0.9), []float64{0, 0}, []float64{1, 1}, 0.6, l, 20000, seed(60))
		near(t, fmt.Sprintf("acceptance at L = %d", l), float64(acc)/20000, w, 0.00005)
	}
	// Trajectory draws the path of the first step of HMC with the same momentum
	rng := seed(66)
	p := []float64{rng.NormFloat64(), rng.NormFloat64()}
	path := Trajectory(GaussGrad(0.9), []float64{-1.5, -1.2}, p, []float64{1, 1}, 0.2, 15)
	ch, acc, _ := HMC(Gauss(0.9), GaussGrad(0.9), []float64{-1.5, -1.2}, []float64{1, 1}, 0.2, 15, 1, seed(66))
	if len(path) != 16 || acc != 1 || path[15][0] != ch[0][0] || path[15][1] != ch[0][1] {
		t.Errorf("trajectory ends at %v, HMC at %v", path[15], ch[0])
	}
}

// TestDims: a standard normal target in 10 and 100 dimensions, 200 000 evaluations of the posterior or of
// its gradient for each sampler. The mean squared jump of x0 for each evaluation falls with d for the
// Metropolis algorithm and the ensemble, and hardly at all for Hamiltonian Monte Carlo. A trajectory of 20
// steps of 0.3 lasts 6, nearly the period 2 pi of the motion, and comes back near where it started.
func TestDims(t *testing.T) {
	want := map[int][5]float64{10: {0.1222, 0.0577, 0.3293, 0.00312, 0.997}, 100: {0.01327, 0.00254, 0.3787,
		0.00319, 0.988}}
	for d, w := range want {
		x0, st, ones := make([]float64, d), make([]float64, d), make([]float64, d)
		for i := range st {
			st[i], ones[i] = 2.38/math.Sqrt(float64(d)), 1
		}
		n := 200000
		ch, _ := Metropolis(Gauss(0), x0, st, n, seed(62))
		near(t, "Metropolis", Jump(ch[n/10:], 0), w[0], 0.005*w[0])
		nw := max(2*d, 32)
		rng := seed(63)
		walkers := make([][]float64, nw)
		for k := range walkers {
			walkers[k] = make([]float64, d)
			for i := range walkers[k] {
				walkers[k][i] = rng.NormFloat64()
			}
		}
		sw := n / nw
		out, _ := Stretch(Gauss(0), walkers, sw, 2, rng)
		c := make([][]float64, sw)
		for s := range out {
			c[s] = out[s][0]
		}
		near(t, "ensemble", Jump(c[sw/10:], 0), w[1], 0.005*w[1])
		m := n / 11
		hc, ha, _ := HMC(Gauss(0), GaussGrad(0), x0, ones, 0.3, 10, m, seed(64))
		near(t, "HMC", Jump(hc[m/10:], 0)/11, w[2], 0.005*w[2])
		near(t, "HMC acceptance", float64(ha)/float64(m), w[4], 0.0005)
		m = n / 21
		hc, _, _ = HMC(Gauss(0), GaussGrad(0), x0, ones, 0.3, 20, m, seed(64))
		near(t, "HMC, a period", Jump(hc[m/10:], 0)/21, w[3], 0.005*w[3])
	}
}

// TestJerkGrad: the gradient of the valley against central differences.
func TestJerkGrad(t *testing.T) {
	sn, err := posterior.ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	lp, g := Jerk(sn), JerkGrad(sn)
	x := []float64{0.04, -0.3, 0.2}
	gx := g(x)
	for i := range x {
		a, b := append([]float64(nil), x...), append([]float64(nil), x...)
		a[i] += 1e-6
		b[i] -= 1e-6
		num := (lp(a) - lp(b)) / 2e-6
		near(t, "gradient", gx[i], num, 1e-4*math.Abs(num))
	}
}

// TestHMCValley: the valley of q0 and j0 with 64 000 gradients, the scale of each coordinate its standard
// deviation. Each trajectory follows the valley: the jump of j0 for each gradient is 0.060, near the 0.0675
// of the ensemble, and three times the best Metropolis chain.
func TestHMCValley(t *testing.T) {
	sn, err := posterior.ReadSN(extract, 0.5)
	if err != nil {
		t.Fatal(err)
	}
	n := 64000 / 21
	ch, acc, _ := HMC(Jerk(sn), JerkGrad(sn), []float64{0.0507, -0.149, -1.08}, []float64{0.0114, 0.129, 0.78},
		0.15, 20, n, seed(65))
	near(t, "acceptance", float64(acc)/float64(n), 0.864, 0.0005)
	near(t, "jump of j0 per gradient", Jump(ch, 2)/21, 0.0597, 0.0005)
	near(t, "mean j0", Mean(ch)[2], -1.08, 0.01)
	near(t, "correlation", Corr(ch, 1, 2), -0.965, 0.0005)
}

// region ringtest
// TestRing: four chains on the damped sine from f = 1.5, 2.5, 3.5 and 4.5 Hz, 20 000 steps each, the first
// 2000 dropped. Two find the true frequency; the chains from 3.5 and 4.5 stay in two false minima. R-hat sees
// it. Four chains started in one false minimum agree with each other, and R-hat is near 1.
func TestRing(t *testing.T) {
	d := RingData()
	c, a := RingProfile(d, 2.0074)
	near(t, "chi2 at the truth", c, 64.12, 0.005)
	near(t, "A", a, 1.0398, 0.00005)
	c, _ = RingProfile(d, 3.4693)
	near(t, "chi2 at the false minimum", c, 2419.2, 0.05)
	lp, st := RingPost(d), []float64{0.035, 0.0084}
	var far [][][]float64
	wantF := []float64{2.0073, 2.0074, 3.4713, 4.1825}
	for k, f0 := range []float64{1.5, 2.5, 3.5, 4.5} {
		ch, _ := Metropolis(lp, []float64{0.5, f0}, st, 20000, seed(uint64(70+k)))
		near(t, "mean f", Mean(ch[2000:])[1], wantF[k], 0.00005)
		far = append(far, ch[2000:])
	}
	near(t, "R-hat of A", RHat(far, 0), 24.11, 0.005)
	near(t, "R-hat of f", RHat(far, 1), 33.05, 0.005)
	near(t, "split R-hat of the chain from 3.5", SplitRHat(far[2:3], 1), 1.038, 0.0005)
	var same [][][]float64
	for k, f0 := range []float64{3.40, 3.45, 3.50, 3.55} {
		ch, _ := Metropolis(lp, []float64{0.13, f0}, st, 20000, seed(uint64(74+k)))
		same = append(same, ch[2000:])
	}
	near(t, "R-hat of A, four chains in the false minimum", RHat(same, 0), 1.0001, 0.00005)
	near(t, "R-hat of f, four chains in the false minimum", RHat(same, 1), 1.0035, 0.00005)
	near(t, "mean f", Mean(same[0])[1], 3.4676, 0.00005)
}

// endregion

// TestRHatLength: four chains from starts spread about the true peak. R-hat of the second halves falls toward
// 1 as the chains grow; with the burn-in kept, R-hat of the split chains is larger.
func TestRHatLength(t *testing.T) {
	lp := RingPost(RingData())
	var good [][][]float64
	for k, f0 := range []float64{1.9, 1.95, 2.05, 2.1} {
		ch, _ := Metropolis(lp, []float64{0.8 + 0.15*float64(k), f0}, []float64{0.035, 0.0084}, 20000,
			seed(uint64(80+k)))
		good = append(good, ch)
	}
	want := map[int][3]float64{50: {1.3518, 1.2496, 1.8546}, 200: {1.0339, 1.0452, 1.0819},
		1000: {1.0063, 1.0121, 1.0221}, 5000: {1.0011, 1.0007, 1.0013}}
	for n, w := range want {
		var half, full [][][]float64
		for _, ch := range good {
			half, full = append(half, ch[n/2:n]), append(full, ch[:n])
		}
		near(t, "R-hat of A", RHat(half, 0), w[0], 0.00005)
		near(t, "R-hat of f with burn-in", RHat(full, 1), w[1], 0.00005)
		near(t, "split R-hat of f with burn-in", SplitRHat(full, 1), w[2], 0.00005)
	}
}

// TestMuFlat: with om = 0 the distance is (1+z) c z/H0, and with om = 1 it is (1+z) (2c/H0) (1 - 1/sqrt(1+z)).
func TestMuFlat(t *testing.T) {
	z := []float64{0.01, 0.1, 0.5, 1, 1.12}
	m0, m1 := MuFlat(z, 0), MuFlat(z, 1)
	for k, zk := range z {
		d0 := (1 + zk) * posterior.C / 70 * zk
		d1 := (1 + zk) * 2 * posterior.C / 70 * (1 - 1/math.Sqrt(1+zk))
		near(t, "om = 0", m0[k], 5*math.Log10(d0)+25, 1e-9)
		near(t, "om = 1", m1[k], 5*math.Log10(d1)+25, 1e-5)
	}
}

// region labtest
// TestLab: four ensembles of 32 walkers for 2000 sweeps on (om, H0, M), from four clouds apart, the first 500
// sweeps dropped. They agree (R-hat below 1.001) on om = 0.353 +- 0.017 and H0 = 71.6 +- 1.0. With the
// uncertainties of the 1829 supernovae alone and no systematic covariance, om = 0.364 +- 0.011.
func TestLab(t *testing.T) {
	nd, err := ReadNodes(nodesFile, nodesCovFile)
	if err != nil {
		t.Fatal(err)
	}
	if len(nd.Z) != 20 {
		t.Fatalf("%d nodes", len(nd.Z))
	}
	post, err := LabPost(nd)
	if err != nil {
		t.Fatal(err)
	}
	var ens [][][]float64
	var all [][]float64
	for e := range 4 {
		rng := seed(uint64(90 + e))
		w := make([][]float64, 32)
		for k := range w {
			w[k] = []float64{0.2 + 0.1*float64(e) + 0.02*rng.NormFloat64(), 66 + 3*float64(e) +
				0.5*rng.NormFloat64(), -19.25 + 0.01*rng.NormFloat64()}
		}
		sw, _ := Stretch(post, w, 2000, 2, rng)
		pts := Flatten(sw, 500)
		ens, all = append(ens, pts), append(all, pts...)
	}
	m := Mean(all)
	near(t, "om", m[0], 0.3529, 0.00005)
	near(t, "H0", m[1], 71.633, 0.0005)
	near(t, "M", m[2], -19.2518, 0.00005)
	near(t, "sd om", SD(all, 0), 0.0168, 0.00005)
	near(t, "sd H0", SD(all, 1), 0.962, 0.0005)
	near(t, "correlation of om and H0", Corr(all, 0, 1), -0.35, 0.03)
	for i := range 3 {
		if r := RHat(ens, i); r > 1.001 {
			t.Errorf("R-hat %d = %g", i, r)
		}
	}
	pm := (m[2] - posterior.MSH0ES) / posterior.USH0ES
	near(t, "chi2 of the nodes", -2*post(m)-pm*pm, 24.86, 0.005)
	hd, err := ReadHD(extract)
	if err != nil {
		t.Fatal(err)
	}
	rng := seed(95)
	w := make([][]float64, 32)
	for k := range w {
		w[k] = []float64{0.35 + 0.02*rng.NormFloat64(), 71 + 0.5*rng.NormFloat64(), -19.25 + 0.01*rng.NormFloat64()}
	}
	dp := DiagPost(hd)
	sw, _ := Stretch(dp, w, 1000, 2, rng)
	pts := Flatten(sw, 250)
	dm := Mean(pts)
	near(t, "supernovae", float64(len(hd.Z)), 1829, 0)
	near(t, "om, uncertainties alone", dm[0], 0.3635, 0.00005)
	near(t, "sd om, uncertainties alone", SD(pts, 0), 0.0114, 0.00005)
	near(t, "H0, uncertainties alone", dm[1], 71.357, 0.0005)
	pm = (dm[2] - posterior.MSH0ES) / posterior.USH0ES
	near(t, "chi2, uncertainties alone", -2*dp(dm)-pm*pm, 1688.2, 0.05)
}

// endregion
