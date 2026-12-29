package mcmc

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/physics3-handbook/examples/F6/nlfit"
	"github.com/tamnd/physics3-handbook/examples/F6/posterior"
)

// Grad is the gradient of the log of a posterior density.
type Grad func(x []float64) []float64

// region hmc
// HMC runs n steps of Hamiltonian Monte Carlo on logPost, whose gradient is grad. The coordinate i is
// measured in units of scale[i]. Each step draws a momentum from N(0, 1) for each coordinate and follows
// the motion with the energy H = -ln p(x) + |p|^2/2 by l leapfrog steps of the length eps. It accepts the
// end of the trajectory with the probability min(1, exp(-dH)), where dH is the error of the energy. It
// returns the chain, the number of trajectories accepted and the error dH of each.
func HMC(logPost LogPost, grad Grad, x0, scale []float64, eps float64, l, n int,
	rng *rand.Rand) ([][]float64, int, []float64) {
	d := len(x0)
	x := append([]float64(nil), x0...)
	lp, g := logPost(x), grad(x)
	chain, dH, acc := make([][]float64, n), make([]float64, n), 0
	for t := range chain {
		p := make([]float64, d)
		h0 := -lp
		for i := range p {
			p[i] = rng.NormFloat64()
			h0 += p[i] * p[i] / 2
		}
		y, gy := append([]float64(nil), x...), g
		for s := 0; s < l; s++ { // the leapfrog: a half kick, a drift, a half kick
			for i := range p {
				p[i] += eps / 2 * scale[i] * gy[i]
				y[i] += eps * scale[i] * p[i]
			}
			gy = grad(y)
			for i := range p {
				p[i] += eps / 2 * scale[i] * gy[i]
			}
		}
		ly := logPost(y)
		h1 := -ly
		for i := range p {
			h1 += p[i] * p[i] / 2
		}
		dH[t] = h1 - h0
		if math.Log(rng.Float64()) < -dH[t] { // a trajectory with dH <= 0 is always accepted
			x, lp, g = y, ly, gy
			acc++
		}
		chain[t] = x
	}
	return chain, acc, dH
}

// endregion

// Trajectory returns the l+1 points of one leapfrog trajectory from x with the momentum p, as in HMC.
func Trajectory(grad Grad, x, p, scale []float64, eps float64, l int) [][]float64 {
	y, q := append([]float64(nil), x...), append([]float64(nil), p...)
	out := [][]float64{append([]float64(nil), y...)}
	g := grad(y)
	for s := 0; s < l; s++ {
		for i := range q {
			q[i] += eps / 2 * scale[i] * g[i]
			y[i] += eps * scale[i] * q[i]
		}
		g = grad(y)
		for i := range q {
			q[i] += eps / 2 * scale[i] * g[i]
		}
		out = append(out, append([]float64(nil), y...))
	}
	return out
}

// GaussGrad is the gradient of Gauss(r), in any number of dimensions.
func GaussGrad(r float64) Grad {
	return func(x []float64) []float64 {
		g := make([]float64, len(x))
		g[0] = -(x[0] - r*x[1]) / (1 - r*r)
		g[1] = -(x[1] - r*x[0]) / (1 - r*r)
		for i := 2; i < len(x); i++ {
			g[i] = -x[i]
		}
		return g
	}
}

// JerkGrad is the gradient of Jerk, from the derivatives of MuJ.
func JerkGrad(sn []posterior.SN) Grad {
	k := 5 / math.Ln10
	return func(x []float64) []float64 {
		g := make([]float64, 3)
		q0, j0 := x[1], x[2]
		for _, p := range sn {
			z := p.Z
			s := 1 + (1-q0)*z/2 - (1-q0-3*q0*q0+j0)*z*z/6
			r := (p.Mu - MuJ(z, q0, j0) - x[0]) / (p.U * p.U)
			g[0] += r
			g[1] += r * k * (-z/2 + (1+6*q0)*z*z/6) / s
			g[2] += r * k * (-z * z / 6) / s
		}
		return g
	}
}

// region rhat
// RHat returns the potential scale reduction of Gelman and Rubin for coordinate i of m chains of n
// points each: W is the mean of the variances within the chains, B/n the variance of their means, and
// R = sqrt(((n-1)/n W + B/n)/W). It is near 1 when the chains agree.
func RHat(chains [][][]float64, i int) float64 {
	m, n := len(chains), len(chains[0])
	means, w := make([]float64, m), 0.0
	for c, ch := range chains {
		for _, p := range ch {
			means[c] += p[i]
		}
		means[c] /= float64(n)
		s := 0.0
		for _, p := range ch {
			s += (p[i] - means[c]) * (p[i] - means[c])
		}
		w += s / float64(n-1) / float64(m)
	}
	mm := 0.0
	for _, v := range means {
		mm += v / float64(m)
	}
	b := 0.0
	for _, v := range means {
		b += (v - mm) * (v - mm) * float64(n) / float64(m-1)
	}
	v := float64(n-1)/float64(n)*w + b/float64(n)
	return math.Sqrt(v / w)
}

// endregion

// SplitRHat cuts each chain into its first and second halves and returns RHat of the 2m halves: a chain
// that drifts has halves that disagree.
func SplitRHat(chains [][][]float64, i int) float64 {
	var halves [][][]float64
	for _, ch := range chains {
		h := len(ch) / 2
		halves = append(halves, ch[:h], ch[h:2*h])
	}
	return RHat(halves, i)
}

// RingData returns the 61 readings of the damped sine of Chapter 3: Ring with A = 1 and f = 2 Hz at
// t = 0, 0.05, ..., 3 s, with u = 0.05, rounded to 0.001.
func RingData() nlfit.Data {
	r := rand.New(rand.NewPCG(3, 7))
	x := make([]float64, 61)
	for i := range x {
		x[i] = 0.05 * float64(i)
	}
	d := nlfit.Simulate(nlfit.Ring, []float64{1, 2}, x, 0.05, r)
	for i := range d.Y {
		d.Y[i] = math.Round(d.Y[i]*1000) / 1000
	}
	return d
}

// RingPost is the posterior of the amplitude A and the frequency f of the damped sine of Chapter 3, with
// flat priors: x = (A, f).
func RingPost(d nlfit.Data) LogPost {
	return func(x []float64) float64 { return -nlfit.Chi2(nlfit.Ring, d, x) / 2 }
}

// RingProfile returns the chi-square of the damped sine at the frequency f with the amplitude at its best,
// and that amplitude: the model is linear in A.
func RingProfile(d nlfit.Data, f float64) (chi2, a float64) {
	sy, sm, syy := 0.0, 0.0, 0.0
	for i, t := range d.X {
		m := nlfit.Ring(t, []float64{1, f})
		w := 1 / (d.U[i] * d.U[i])
		sy += d.Y[i] * m * w
		sm += m * m * w
		syy += d.Y[i] * d.Y[i] * w
	}
	return syy - sy*sy/sm, sy / sm
}
