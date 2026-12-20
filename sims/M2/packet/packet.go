package main

import (
	"math"
	"math/cmplx"
)

// Medium is a dispersion relation omega(k) for k > 0, in the units k0 = 1 and omega(k0) = 1, with its derivative.
type Medium struct {
	Name  string
	Omega func(k float64) float64
	Group func(k float64) float64 // d omega/dk
	Curve func(k float64) float64 // d^2 omega/dk^2
}

// Media gives the four media of M2 Chapter 10, each scaled so that the carrier k0 = 1 has omega = 1 (and so the
// phase velocity 1):
//   - line: omega = k, no dispersion;
//   - lattice: the chain of beads with spacing a = pi/2 (k0 a = pi/2), omega = sqrt(2) sin(k a/2), cut-off at k = 2;
//   - stiff: a stiff string, omega = k sqrt((1 + k^2)/2);
//   - water: deep water waves, omega = sqrt(k).
func Media() []Medium {
	const a = math.Pi / 2
	return []Medium{
		{"line", func(k float64) float64 { return k }, func(float64) float64 { return 1 }, func(float64) float64 { return 0 }},
		{"lattice",
			func(k float64) float64 { return math.Sqrt2 * math.Sin(k*a/2) },
			func(k float64) float64 { return math.Sqrt2 * a / 2 * math.Cos(k*a/2) },
			func(k float64) float64 { return -math.Sqrt2 * a * a / 4 * math.Sin(k*a/2) }},
		{"stiff",
			func(k float64) float64 { return k * math.Sqrt((1+k*k)/2) },
			func(k float64) float64 { return (1 + 2*k*k) / math.Sqrt(2*(1+k*k)) },
			func(k float64) float64 { return k * (3 + 2*k*k) / (math.Sqrt(2) * math.Pow(1+k*k, 1.5)) }},
		{"water",
			func(k float64) float64 { return math.Sqrt(k) },
			func(k float64) float64 { return 0.5 / math.Sqrt(k) },
			func(k float64) float64 { return -0.25 * math.Pow(k, -1.5) }},
	}
}

// FFT computes the discrete Fourier transform of x in place, X_j = sum_n x_n e^{-2 pi i j n/N} (inverse: the sum
// with e^{+2 pi i j n/N}, divided by N). len(x) must be a power of 2.
func FFT(x []complex128, inverse bool) {
	n := len(x)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			x[i], x[j] = x[j], x[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1
	}
	for size := 2; size <= n; size <<= 1 {
		w := cmplx.Exp(complex(0, sign*2*math.Pi/float64(size)))
		for start := 0; start < n; start += size {
			wk := complex(1, 0)
			for k := range size / 2 {
				u, v := x[start+k], x[start+k+size/2]*wk
				x[start+k], x[start+k+size/2] = u+v, u-v
				wk *= w
			}
		}
	}
	if inverse {
		for i := range x {
			x[i] /= complex(float64(n), 0)
		}
	}
}

// Grid is a periodic grid of N points from X0 with the step DX, and its wave numbers.
type Grid struct {
	X0, DX float64
	N      int
}

// X is the position of point i.
func (g Grid) X(i int) float64 { return g.X0 + float64(i)*g.DX }

// K is the wave number of Fourier component j, from -pi/DX to pi/DX.
func (g Grid) K(j int) float64 {
	if j > g.N/2 {
		j -= g.N
	}
	return 2 * math.Pi * float64(j) / (float64(g.N) * g.DX)
}

// Packet is a Gaussian packet u = e^{-(x - xc)^2/(2 sigma^2)} e^{i k0 (x - xc)} in its Fourier components. The
// displacement is Re u, and |u| is the envelope.
type Packet struct {
	G    Grid
	Spec []complex128 // the transform of u at t = 0, phase measured from x = X0
}

// NewPacket makes the packet on the grid g.
func NewPacket(g Grid, xc, sigma, k0 float64) Packet {
	u := make([]complex128, g.N)
	for i := range u {
		d := g.X(i) - xc
		u[i] = complex(math.Exp(-d*d/(2*sigma*sigma)), 0) * cmplx.Exp(complex(0, k0*d))
	}
	FFT(u, false)
	return Packet{G: g, Spec: u}
}

// At gives u at the time t in the medium md: each component moves as e^{-i omega(k) t}. Components with k <= 0
// are taken as 0; the packet has none to round-off.
func (p Packet) At(md Medium, t float64) []complex128 {
	u := make([]complex128, p.G.N)
	for j, c := range p.Spec {
		if k := p.G.K(j); k > 0 {
			u[j] = c * cmplx.Exp(complex(0, -md.Omega(k)*t))
		}
	}
	FFT(u, true)
	return u
}

// Moments gives the centre <x> and the rms width sqrt(<x^2> - <x>^2) of |u|^2.
func Moments(g Grid, u []complex128) (mean, width float64) {
	var s0, s1, s2 float64
	for i, c := range u {
		w := real(c)*real(c) + imag(c)*imag(c)
		x := g.X(i)
		s0, s1, s2 = s0+w, s1+w*x, s2+w*x*x
	}
	mean = s1 / s0
	return mean, math.Sqrt(s2/s0 - mean*mean)
}

// Predict gives the exact centre and width of the packet at the time t from its spectrum: <x>(t) = <x>(0) + t <v_g>
// and <x^2>(t) - <x>(t)^2 = width0^2 + t^2 Var(v_g), the averages taken over |U(k)|^2. These hold for any omega(k)
// for a packet with no chirp at t = 0.
func (p Packet) Predict(md Medium, mean0, width0, t float64) (mean, width float64) {
	var s0, s1, s2 float64
	for j, c := range p.Spec {
		k := p.G.K(j)
		if k <= 0 {
			continue
		}
		w := real(c)*real(c) + imag(c)*imag(c)
		v := md.Group(k)
		s0, s1, s2 = s0+w, s1+w*v, s2+w*v*v
	}
	vm := s1 / s0
	return mean0 + t*vm, math.Sqrt(width0*width0 + t*t*(s2/s0-vm*vm))
}

// Peak gives the position of the largest |u|, refined by a parabola through the three points around it.
func Peak(g Grid, u []complex128) float64 {
	best := 0
	for i := range u {
		if cmplx.Abs(u[i]) > cmplx.Abs(u[best]) {
			best = i
		}
	}
	l, c, r := cmplx.Abs(u[(best-1+g.N)%g.N]), cmplx.Abs(u[best]), cmplx.Abs(u[(best+1)%g.N])
	return g.X(best) + g.DX*(l-r)/(2*(l-2*c+r))
}

// Crest gives the position of the crest of Re u nearest to x, the largest Re u within half a wavelength 2 pi/k0,
// refined by a parabola.
func Crest(g Grid, u []complex128, x, k0 float64) float64 {
	half := int(math.Pi / k0 / g.DX)
	i0 := int(math.Round((x - g.X0) / g.DX))
	best := i0
	for i := i0 - half; i <= i0+half; i++ {
		if real(u[(i%g.N+g.N)%g.N]) > real(u[(best%g.N+g.N)%g.N]) {
			best = i
		}
	}
	at := func(i int) float64 { return real(u[(i%g.N+g.N)%g.N]) }
	l, c, r := at(best-1), at(best), at(best+1)
	return g.X(best) + g.DX*(l-r)/(2*(l-2*c+r))
}

// Gaussian is the rms width of |u|^2 for a quadratic omega(k) with the curvature beta:
// (sigma/sqrt(2)) sqrt(1 + (beta t/sigma^2)^2).
func Gaussian(sigma, beta, t float64) float64 {
	return sigma / math.Sqrt2 * math.Sqrt(1+math.Pow(beta*t/(sigma*sigma), 2))
}
