package model

import (
	"math"
	"math/rand"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const dataDir = "../../../../data"

func read(t *testing.T, name string) []Star {
	t.Helper()
	f, err := os.Open(filepath.Join(dataDir, name))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	s, err := ReadCSV(f)
	if err != nil {
		t.Fatal(err)
	}
	return s
}

// A synthetic star of known parallax and absolute magnitude gives its magnitude back, from the Sun at 10 pc to a
// white dwarf at 100 pc and Proxima at 1.3 pc.
func TestSyntheticStar(t *testing.T) {
	for _, plx := range []float64{10, 25, 100, 768.0665} {
		for _, m := range []float64{-5, SunMG, 11.13, 15.5} {
			g := m - 5*math.Log10(plx) + 10
			if got := AbsMag(g, plx); math.Abs(got-m) > 1e-12 {
				t.Errorf("parallax %g mas, M_G %g: got %.15f", plx, m, got)
			}
		}
	}
	// at 10 pc the absolute magnitude is the magnitude, and at 100 pc it is 5 less
	if math.Abs(AbsMag(7.3, 100)-7.3) > 1e-12 || math.Abs(AbsMag(7.3, 10)-2.3) > 1e-12 {
		t.Errorf("AbsMag at 10 and 100 pc: %g, %g", AbsMag(7.3, 100), AbsMag(7.3, 10))
	}
	// the Sun at 10 pc, G = 4.635, read back from a row of an extract
	in := "# a synthetic star\nsource_id,parallax,parallax_error,phot_g_mean_mag,bp_rp\n1,100.0,1.0,4.635,0.823\n"
	s, err := ReadCSV(strings.NewReader(in))
	if err != nil || len(s) != 1 {
		t.Fatal(s, err)
	}
	p := Place(s[0])
	if math.Abs(p.MG-SunMG) > 1e-12 || p.Group != "main sequence" || !math.IsNaN(p.RUWE) {
		t.Errorf("the synthetic Sun: %+v", p)
	}
	if math.Abs(p.SigMG-0.0217147) > 1e-7 {
		t.Errorf("the error of M_G for a parallax known to 1 percent: %g, want 0.0217", p.SigMG)
	}
}

// The first-order error (5/ln 10) s/w against the exact half-width of the range of M_G for w - s to w + s, which is
// (5/ln 10) atanh(s/w): the first order is low by the fraction r^2/3 to leading order, and by less than
// r^2/(3(1 - r^2)) for r = s/w < 1. At s/w = 0.1 the first order is 0.3 percent low. The bright side of the exact range is longer than the faint side.
func TestFirstOrderError(t *testing.T) {
	for _, r := range []float64{0.001, 0.01, 0.05, 0.1, 0.2} {
		plx, g := 20.0, 12.0
		b, f := AbsMagRange(g, plx, r*plx)
		half := (f - b) / 2
		if math.Abs(half-K*math.Atanh(r)) > 1e-12 {
			t.Errorf("r = %g: half-width %.12f, want %.12f", r, half, K*math.Atanh(r))
		}
		first := SigmaAbsMag(plx, r*plx)
		if d := 1 - first/half; d < 0 || d > r*r/(3*(1-r*r)) {
			t.Errorf("r = %g: first order %.6f against %.6f, off by %.2e", r, first, half, d)
		}
		if m := AbsMag(g, plx); !(m-b > f-m) {
			t.Errorf("r = %g: the bright side %.4f is not longer than the faint side %.4f", r, m-b, f-m)
		}
	}
	if b, _ := AbsMagRange(12, 1, 1); !math.IsInf(b, -1) {
		t.Errorf("a parallax within one error of zero has no bright end: %g", b)
	}
	if math.Abs(SigmaAbsMag(20, 2)-0.2171472) > 1e-7 {
		t.Errorf("the error at the cut of 10 percent: %g, want 0.217", SigmaAbsMag(20, 2))
	}
}

// Random parallaxes with a Gaussian error of 1 percent spread M_G by the first-order error, within 1 percent.
func TestErrorBySampling(t *testing.T) {
	rng := rand.New(rand.NewSource(8))
	plx, sig, g := 25.0, 0.25, 10.0
	n, s1, s2 := 200000, 0.0, 0.0
	for i := 0; i < n; i++ {
		m := AbsMag(g, plx+sig*rng.NormFloat64())
		s1 += m
		s2 += m * m
	}
	mean := s1 / float64(n)
	sd := math.Sqrt(s2/float64(n) - mean*mean)
	if want := SigmaAbsMag(plx, sig); math.Abs(sd/want-1) > 0.01 {
		t.Errorf("spread %.5f, first order %.5f", sd, want)
	}
}

// The cut keeps a star when s/w is below the limit, and only with a magnitude, a colour and a positive parallax.
func TestCut(t *testing.T) {
	nan := math.NaN()
	stars := []Star{
		{ID: "a", Parallax: 20, ParallaxError: 1, G: 10, BPRP: 1},       // 5 percent: kept
		{ID: "b", Parallax: 20, ParallaxError: 1.998, G: 10, BPRP: 1},   // 9.99 percent: kept
		{ID: "c", Parallax: 20, ParallaxError: 2, G: 10, BPRP: 1},       // 10 percent: out, as parallax_over_error > 10
		{ID: "d", Parallax: 20, ParallaxError: 3, G: 10, BPRP: 1},       // 15 percent: out
		{ID: "e", Parallax: 20, ParallaxError: 1, G: 10, BPRP: nan},     // no colour: out
		{ID: "f", Parallax: 20, ParallaxError: 1, G: nan, BPRP: 1},      // no G: out
		{ID: "g", Parallax: -0.5, ParallaxError: 0.01, G: 10, BPRP: 1},  // negative parallax: out
		{ID: "h", Parallax: 200, ParallaxError: 0.02, G: 12, BPRP: 0.1}, // 0.01 percent: kept, a white dwarf
	}
	p := Points(stars, 0.1)
	if len(p) != 3 || p[0].ID != "a" || p[1].ID != "b" || p[2].ID != "h" {
		t.Fatalf("kept %v", p)
	}
	if p[2].Group != "white dwarf" || math.Abs(p[2].MG-13.505149978) > 1e-8 {
		t.Errorf("star h: %+v", p[2])
	}
	if len(Points(stars, 0.2)) != 5 || len(Points(stars, 0.001)) != 1 {
		t.Errorf("cuts of 20 and 0.1 percent keep %d and %d", len(Points(stars, 0.2)), len(Points(stars, 0.001)))
	}
	if Group(1.2, 0.5) != "giant" || Group(0.5, 0.5) != "main sequence" || Group(2.5, 12) != "main sequence" {
		t.Error("the borders of the groups")
	}
}

// The extract data/A1/gaia-dr3-100pc has the counts of its CITATION.md: 12 665 sources, 1654 with no colour and 27
// with no G; 8270 with parallax_over_error > 10, of which 7765 have a colour (and a G).
func TestExtract(t *testing.T) {
	s := read(t, "A1/gaia-dr3-100pc/extract/sample-100pc.csv")
	nc, ng, n10 := 0, 0, 0
	for _, x := range s {
		if math.IsNaN(x.BPRP) {
			nc++
		}
		if math.IsNaN(x.G) {
			ng++
		}
		if x.Parallax <= 10 {
			t.Fatalf("source %s has parallax %g", x.ID, x.Parallax)
		}
		if x.Parallax > 10*x.ParallaxError {
			n10++
		}
	}
	if len(s) != 12665 || nc != 1654 || ng != 27 || n10 != 8270 {
		t.Errorf("%d sources, %d with no colour, %d with no G, %d with parallax_over_error > 10", len(s), nc, ng, n10)
	}
	if n := len(Points(s, 0.1)); n != 7765 {
		t.Errorf("the cut of 10 percent keeps %d, want 7765", n)
	}
}

// The Sun lies within the main sequence of the sample: at its colour, 0.823 +- 0.05, the stars of the main sequence
// with a parallax error below 10 percent have M_G from about 4.0 to 4.9 (16th to 84th percentile), with the median
// within 0.1 mag of the Sun. The Sun is in none of the other groups.
func TestSunOnTheMainSequence(t *testing.T) {
	s := read(t, "A1/gaia-dr3-100pc/extract/sample-100pc.csv")
	b := MainSequence(Points(s, 0.1), SunBPRP, 0.05)
	t.Logf("main sequence at BP-RP = %.3f +- %.2f: %d stars, M_G %.3f, %.3f, %.3f", b.BPRP, b.Half, b.N, b.Lo, b.Mid,
		b.Hi)
	if b.N < 100 || !(b.Lo < SunMG && SunMG < b.Hi) || math.Abs(b.Mid-SunMG) > 0.1 || b.Hi-b.Lo > 1.5 {
		t.Errorf("the Sun at M_G = %.3f is not inside the band %+v", SunMG, b)
	}
	if g := Group(SunBPRP, SunMG); g != "main sequence" {
		t.Errorf("the Sun is a %s", g)
	}
	// the band is that of the main sequence at each colour, and not a property of the Sun's colour: it moves down
	// the page as the colour grows
	prev := -10.0
	for _, c := range []float64{0.2, 0.5, 0.823, 1.2, 1.8, 2.5} {
		m := MainSequence(Points(s, 0.1), c, 0.05).Mid
		if m < prev+0.5 {
			t.Errorf("the median of the main sequence at BP-RP = %g is %.2f, after %.2f", c, m, prev)
		}
		prev = m
	}
}

// A tighter cut keeps fewer stars and smaller errors; the cut of 10 percent keeps no error above 0.217 mag.
func TestCuts(t *testing.T) {
	s := read(t, "A1/gaia-dr3-100pc/extract/sample-100pc.csv")
	cs := Cuts(s, []float64{0.01, 0.02, 0.05, 0.1, 0.2})
	for i, c := range cs {
		if c.MaxSig > K*c.MaxRel || c.N != c.MainSequence+c.WD+c.Giant {
			t.Errorf("cut %g: %+v", c.MaxRel, c)
		}
		if i > 0 && (c.N <= cs[i-1].N || c.MedianSig <= cs[i-1].MedianSig) {
			t.Errorf("cut %g keeps %d with median error %.4f, after %d and %.4f", c.MaxRel, c.N, c.MedianSig,
				cs[i-1].N, cs[i-1].MedianSig)
		}
	}
}

// The Hyades of data/A1/gaia-dr3-hyades: 514 of the 515 members have a parallax, and 510 of them a G and a colour.
// All have parallax errors below 3 percent, so the cut of 10 percent keeps all 510.
func TestHyades(t *testing.T) {
	s := read(t, "A1/gaia-dr3-hyades/extract/hyades.csv")
	p := Points(s, 0.1)
	if len(s) != 515 || len(p) != 510 || len(Points(s, 0.03)) != 510 {
		t.Errorf("%d members, %d kept", len(s), len(p))
	}
}
