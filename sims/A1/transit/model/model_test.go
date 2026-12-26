package model

import (
	"math"
	"os"
	"path/filepath"
	"testing"
)

const dataFile = "../../../../data/A1/tess-hot-jupiter/extract/hd209458-s56.csv"

// With u = 0 the star is a disk of even brightness, and the light that the planet hides is the exact area of the
// overlap: k^2 inside the disk, the lens on the limb and nothing outside.
func TestUniformLimit(t *testing.T) {
	for _, k := range []float64{0.01, 0.05, 0.1214, 0.3, 0.6} {
		for i := 0; i <= 200; i++ {
			z := (1 + k + 0.1) * float64(i) / 200
			if got, want := Flux(z, k, 0), 1-Overlap(z, k); math.Abs(got-want) > 1e-15 {
				t.Errorf("k %g, z %.4f: flux %.9f, exact %.9f", k, z, got, want)
			}
		}
		// k^2 inside the disk, by the formula of the lens just inside the contact
		if got := Overlap(1-k-1e-9, k); math.Abs(got-k*k) > 1e-6*k*k {
			t.Errorf("k %g: the lens at the second contact %.12g, k^2 %.12g", k, got, k*k)
		}
	}
	// two equal disks of radius 1 whose centres are 1 apart overlap in 2 pi/3 - sqrt(3)/2
	if got, want := Overlap(1, 1), (2*math.Pi/3-math.Sqrt(3)/2)/math.Pi; math.Abs(got-want) > 1e-14 {
		t.Errorf("lens of two unit disks: %.15f, want %.15f", got, want)
	}
	// the planet touches the limb from inside and from outside
	k := 0.1
	if Overlap(1-k, k) != k*k || Overlap(1+k, k) != 0 || Flux(1+k, k, 0.6) != 1 {
		t.Error("the contacts")
	}
	// a planet larger than the star hides it all
	if Overlap(0.2, 1.5) != 1 || Flux(0.2, 1.5, 0.6) != 0 {
		t.Errorf("a planet larger than the star: %g, %g", Overlap(0.2, 1.5), Flux(0.2, 1.5, 0.6))
	}
}

// The darkened star against a sum over a fine polar grid on the planet, 1500 rings by 3000 angles, to 2e-6 of the
// light of the star: in the middle of the disk, on the limb, and with the planet over the centre.
func TestDarkened(t *testing.T) {
	brute := func(z, k, u float64) float64 {
		const nr, nt = 1500, 3000
		sum := 0.0
		for i := 0; i < nr; i++ {
			rho := k * (float64(i) + 0.5) / nr
			for j := 0; j < nt; j++ {
				th := 2 * math.Pi * (float64(j) + 0.5) / nt
				x, y := z+rho*math.Cos(th), rho*math.Sin(th)
				if r2 := x*x + y*y; r2 < 1 {
					sum += Brightness(math.Sqrt(r2), u) * rho
				}
			}
		}
		return 1 - sum*(k/nr)*(2*math.Pi/nt)/(math.Pi*(1-u/3))
	}
	for _, c := range [][3]float64{{0.5, 0.12, 0.42}, {0.05, 0.12, 0.42}, {0.95, 0.12, 0.6}, {1.05, 0.12, 0.42},
		{0.1, 0.3, 1}, {0.7, 0.3, 0.2}} {
		if got, want := Flux(c[0], c[1], c[2]), brute(c[0], c[1], c[2]); math.Abs(got-want) > 2e-6 {
			t.Errorf("z %g, k %g, u %g: flux %.9f, grid %.9f", c[0], c[1], c[2], got, want)
		}
	}
}

// The quadratic law: with u2 = 0 it is Flux; the integral of r^2 over a planet inside the disk is
// pi k^2 (z^2 + k^2/2), to 1e-5 of itself with the Steps rings; and it agrees with the polar grid of TestDarkened to 2e-6.
func TestQuad(t *testing.T) {
	for _, z := range []float64{0, 0.05, 0.5, 0.88, 0.95, 1.05, 1.11} {
		if d := math.Abs(FluxQuad(z, 0.12, 0.42, 0) - Flux(z, 0.12, 0.42)); d > 1e-15 {
			t.Errorf("z %g: u2 = 0 differs from Flux by %g", z, d)
		}
	}
	for _, c := range [][2]float64{{0.5, 0.12}, {0.05, 0.12}, {0.3, 0.6}} {
		z, k := c[0], c[1]
		if got, want := coveredR2(z, k), math.Pi*k*k*(z*z+k*k/2); math.Abs(got/want-1) > 1e-5 {
			t.Errorf("z %g, k %g: integral of r^2 %.12f, want %.12f", z, k, got, want)
		}
	}
	if FluxQuad(0.2, 1.5, 0.3, 0.2) != 0 || FluxQuad(1.2, 0.1, 0.3, 0.2) != 1 {
		t.Error("a planet larger than the star, or off it")
	}
	brute := func(z, k, u1, u2 float64) float64 {
		const nr, nt = 1500, 3000
		sum := 0.0
		for i := 0; i < nr; i++ {
			rho := k * (float64(i) + 0.5) / nr
			for j := 0; j < nt; j++ {
				th := 2 * math.Pi * (float64(j) + 0.5) / nt
				x, y := z+rho*math.Cos(th), rho*math.Sin(th)
				if r2 := x*x + y*y; r2 < 1 {
					m := 1 - math.Sqrt(1-r2)
					sum += (1 - u1*m - u2*m*m) * rho
				}
			}
		}
		return 1 - sum*(k/nr)*(2*math.Pi/nt)/(math.Pi*(1-u1/3-u2/6))
	}
	for _, c := range [][4]float64{{0.5, 0.12, 0.3, 0.2}, {0.05, 0.12, 0.2, 0.36}, {0.95, 0.12, 0.3, 0.2},
		{1.05, 0.12, 0.3, 0.2}, {0.1, 0.3, 0.5, 0.4}} {
		if got, want := FluxQuad(c[0], c[1], c[2], c[3]), brute(c[0], c[1], c[2], c[3]); math.Abs(got-want) > 2e-6 {
			t.Errorf("%v: flux %.9f, grid %.9f", c, got, want)
		}
	}
}

// A small planet hides the light of the patch it covers. At the distance r from the centre the depth is
// k^2 (I(r) + (k^2/8) lap I(r)) / (1 - u/3), where lap I = -u ((1 - r^2)^(-3/2) + (1 - r^2)^(-1/2)) is the
// Laplacian of the law; the second term is the mean of the curvature of I over the planet. For k = 0.01 the two
// agree to 1e-5, the size of the next term at r = 0.95. At the centre a darkened star gives a dip deeper than k^2 by 1/(1 - u/3); near the limb a
// shallower one.
func TestSmallPlanet(t *testing.T) {
	k := 0.01
	for _, u := range []float64{0, 0.3, 0.42, 0.6, 1} {
		for _, r := range []float64{0, 0.3, 0.51, 0.8, 0.95} {
			m := 1 - r*r
			lap := -u * (math.Pow(m, -1.5) + math.Pow(m, -0.5))
			want := k * k * (Brightness(r, u) + k*k/8*lap) / (1 - u/3)
			got := 1 - Flux(r, k, u)
			if math.Abs(got/want-1) > 1e-5 {
				t.Errorf("u %g, r %g: depth %.10g, small-planet formula %.10g", u, r, got, want)
			}
		}
	}
	if d := 1 - Flux(0, 0.1, 0.6); d <= 0.01 || Flux(0.3, 0.1, 0.6) != Flux(-0.3, 0.1, 0.6) {
		t.Errorf("the centre: %g", d)
	}
}

// The depth grows smoothly as the planet comes in: no step larger than the change of the exact overlap allows.
func TestSmooth(t *testing.T) {
	k, u := 0.12, 0.42
	prev := Flux(1+k, k, u)
	for i := 1; i <= 2000; i++ {
		z := (1 + k) * (1 - float64(i)/2000)
		f := Flux(z, k, u)
		if f > prev+1e-12 || prev-f > 2e-4 {
			t.Fatalf("z %.5f: flux %.9f after %.9f", z, f, prev)
		}
		prev = f
	}
}

// The orbit: z = b at the middle, z = 1 + k at the first and fourth contacts, and the duration against the
// formula (P/pi) asin(sqrt((1 + k)^2 - b^2)/(aR sin i)).
func TestOrbit(t *testing.T) {
	p := Params{K: 0.12, B: 0.5, AR: 8.7, U: 0.4}
	P := 3.5247
	if z := Z(0, P, p.AR, p.B); math.Abs(z-p.B) > 1e-12 {
		t.Errorf("z at the middle %g", z)
	}
	d := Duration(p, P)
	for _, s := range []float64{-1, 1} {
		if z := Z(s*d/2, P, p.AR, p.B); math.Abs(z-(1+p.K)) > 1e-9 {
			t.Errorf("z at the contact %.12f", z)
		}
	}
	if Model(d/2+1e-6, p, P, 0, 0) != 1 || Model(0.6*P, p, P, 0, 0) != 1 {
		t.Error("light outside the transit, or the planet behind the star")
	}
	if Duration(Params{K: 0.1, B: 1.2, AR: 8}, P) != 0 {
		t.Error("a planet that misses the star")
	}
	// the density of the Sun from the Earth: aR = 215.03, P = 1 yr, 1410 kg/m^3 to 1 percent
	if rho := StarDensity(1.495978707e11/6.957e8, 365.25*86400); math.Abs(rho/1410-1) > 0.01 {
		t.Errorf("the density of the Sun %g", rho)
	}
}

// A synthetic folded curve with no noise gives its parameters back, and the ephemeris of exact times gives the
// period and T0 back to round-off.
func TestRecover(t *testing.T) {
	P, w := 3.5247, 5.0/1440
	want := Params{K: 0.122, B: 0.53, AR: 8.7, U: 0.41}
	var bins []Bin
	for i := -100; i <= 100; i++ {
		x := float64(i) * w
		bins = append(bins, Bin{x, Model(x, want, P, w, 5), 50})
	}
	f := Fitter{Bins: bins, P: P, W: w, Sub: 5, Sigma: 1e-4}
	got, c := f.Fit(Params{K: 0.12, B: 0.45, AR: 9, U: 0.5})
	if c > 1e-3 || math.Abs(got.K-want.K) > 2e-4 || math.Abs(got.B-want.B) > 0.01 || math.Abs(got.AR-want.AR) > 0.03 ||
		math.Abs(got.U-want.U) > 0.01 {
		t.Errorf("fit %+v, chi2 %g; want %+v", got, c, want)
	}
	n := []int{0, 1, 2, 4, 5, 7}
	var ts []float64
	for _, x := range n {
		ts = append(ts, 2826.781+float64(x)*P)
	}
	e, err := FitEphemeris(n, ts)
	if err != nil || math.Abs(e.P-P) > 1e-10 || math.Abs(e.T0-2826.781) > 1e-9 || e.SigP > 1e-9 {
		t.Errorf("ephemeris %+v %v", e, err)
	}
	if _, err := FitEphemeris(n[:2], ts[:2]); err == nil {
		t.Error("two transits")
	}
	// a window of a synthetic transit shifted by 1.5 minutes: MidTime finds the shift
	var obs []Obs
	for i := -250; i <= 250; i++ {
		x := float64(i) / 720
		obs = append(obs, Obs{x, Model(x-1.5/1440, want, P, 0, 0), 2.3e-4})
	}
	s, sig := MidTime(Window{Obs: obs}, want, P, 0.02)
	if math.Abs(s*1440-1.5) > 1e-4 || !(sig > 0 && sig < 1e-3) {
		t.Errorf("shift %g min, error %g d", s*1440, sig)
	}
	// a parabola chi^2 = ((k - 0.1)/0.002)^2 has the error 0.002
	if e := Curvature(1, 0, 1, 0.002); math.Abs(e-0.002) > 1e-15 {
		t.Errorf("curvature %g", e)
	}
}

// The light curve of TESS: 18 792 rows, 18 791 with the flag 0, eight windows with a transit, and dips of about
// 1.6 percent.
func TestData(t *testing.T) {
	f, err := os.Open(filepath.FromSlash(dataFile))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	obs, rows, err := ReadCSV(f)
	if err != nil {
		t.Fatal(err)
	}
	if rows != 18792 || len(obs) != 18791 {
		t.Fatalf("%d rows, %d good", rows, len(obs))
	}
	ws := Windows(obs, 2826.781, 3.52473, 0.35, 0.1, 100)
	if len(ws) != 8 {
		t.Fatalf("%d windows", len(ws))
	}
	bins := Fold(ws, 5.0/1440, 6)
	min := 1.0
	for _, b := range bins {
		min = math.Min(min, b.F)
	}
	if d := 1 - min; d < 0.0155 || d > 0.0168 {
		t.Errorf("the deepest bin %g", d)
	}
	if s := Scatter(bins, 0.1); s < 5e-5 || s > 1.2e-4 {
		t.Errorf("the scatter of a bin %g", s)
	}
}
