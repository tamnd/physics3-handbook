package main

import (
	"math"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestJacobi(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	n := 7
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	for i := range n {
		for j := i; j < n; j++ {
			a[i][j] = r.Float64()*2 - 1
			a[j][i] = a[i][j]
		}
	}
	vals, v := Jacobi(a)
	for k := range n {
		if k > 0 && vals[k] < vals[k-1] {
			t.Errorf("eigenvalues not in order: %v", vals)
		}
		for i := range n {
			av := 0.0
			for j := range n {
				av += a[i][j] * v[j][k]
			}
			if math.Abs(av-vals[k]*v[i][k]) > 1e-12 {
				t.Errorf("A v != lambda v for %d: %g", k, av-vals[k]*v[i][k])
			}
		}
		for l := range n {
			dot := 0.0
			for i := range n {
				dot += v[i][k] * v[i][l]
			}
			want := 0.0
			if k == l {
				want = 1
			}
			if math.Abs(dot-want) > 1e-12 {
				t.Errorf("vectors %d and %d: dot %g", k, l, dot)
			}
		}
	}
}

func TestUniform(t *testing.T) {
	for _, N := range []int{1, 2, 5, 30} {
		om, sh := Uniform(N, 2, 3).Modes()
		for n := 1; n <= N; n++ {
			if ex := UniformOmega(n, N, 2, 3); math.Abs(om[n-1]-ex) > 1e-12 {
				t.Errorf("N = %d, mode %d: %g against %g", N, n, om[n-1], ex)
			}
			s := shapeScaled(sh[n-1])
			for j := 1; j <= N; j++ {
				if ex := math.Sin(float64(j*n) * math.Pi / float64(N+1)); math.Abs(s[j-1]-ex) > 1e-10 {
					t.Errorf("N = %d, mode %d, bead %d: %g against %g", N, n, j, s[j-1], ex)
				}
			}
		}
	}
}

func TestTwo(t *testing.T) {
	// two equal masses, wall springs k and a coupling spring kc: sqrt(k/m) in phase, sqrt((k + 2 kc)/m) opposite
	m, k, kc := 0.5, 4.0, 0.3
	c := Chain{Mass: []float64{m, m}, Spring: []float64{k, kc, k}}
	om, sh := c.Modes()
	if math.Abs(om[0]-math.Sqrt(k/m)) > 1e-12 || math.Abs(om[1]-math.Sqrt((k+2*kc)/m)) > 1e-12 {
		t.Errorf("omega %v", om)
	}
	if math.Abs(sh[0][0]-sh[0][1]) > 1e-12 || math.Abs(sh[1][0]+sh[1][1]) > 1e-12 {
		t.Errorf("shapes %v", sh)
	}
}

func TestDiatomic(t *testing.T) {
	m1, m2, k := 1.0, 3.0, 2.0
	om, _ := Diatomic(12, m1, m2, k).Modes()
	var want []float64
	for p := range 12 {
		ac, op := DiatomicOmega(2*math.Pi*float64(p)/(12*2), 2, m1, m2, k)
		want = append(want, ac, op)
	}
	sortFloats(want)
	for i := range want {
		if math.Abs(om[i]*om[i]-want[i]*want[i]) > 1e-12 {
			t.Errorf("mode %d: %g against %g", i, om[i], want[i])
		}
	}
	// the gap lies between sqrt(2k/m2) and sqrt(2k/m1), with no mode in it
	lo, hi := math.Sqrt(2*k/m2), math.Sqrt(2*k/m1)
	for _, w := range om {
		if w > lo+1e-9 && w < hi-1e-9 {
			t.Errorf("mode %g in the gap (%g, %g)", w, lo, hi)
		}
	}
	if ac, op := DiatomicOmega(math.Pi/2, 2, m1, m2, k); math.Abs(ac-lo) > 1e-12 || math.Abs(op-hi) > 1e-12 {
		t.Errorf("zone edge %g, %g", ac, op)
	}
}

func TestModal(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	c := Uniform(8, 1, 1)
	c.Mass[3] = 2.5 // a heavy bead: the modes are not sines, the motion is still their sum
	om, sh := c.Modes()
	s0 := State{X: make([]float64, 8), V: make([]float64, 8)}
	for j := range s0.X {
		s0.X[j], s0.V[j] = r.Float64()-0.5, r.Float64()-0.5
	}
	_, en := ModalMotion(c, om, sh, s0, 0)
	total := 0.0
	for _, e := range en {
		total += e
	}
	if math.Abs(total-c.Energy(s0)) > 1e-12 {
		t.Errorf("modal energy %g against %g", total, c.Energy(s0))
	}
	h := 1e-3
	s := s0
	for i := range 20000 {
		s = c.Step(s, float64(i)*h, h, nil)
	}
	ex, _ := ModalMotion(c, om, sh, s0, 20)
	for j := range ex.X {
		if math.Abs(ex.X[j]-s.X[j]) > 1e-5 || math.Abs(ex.V[j]-s.V[j]) > 1e-5 {
			t.Errorf("bead %d: x %g against %g, v %g against %g", j, s.X[j], ex.X[j], s.V[j], ex.V[j])
		}
	}
	if math.Abs(c.Energy(s)/total-1) > 1e-5 {
		t.Errorf("Verlet energy %g against %g", c.Energy(s), total)
	}
}

func TestDecay(t *testing.T) {
	m, k := 1.5, 2.0
	for _, w := range []float64{2.5, 3, 5} {
		mu := Decay(w, m, k)
		x := func(j int) float64 { return math.Pow(-1, float64(j)) * math.Exp(-mu*float64(j)) }
		for j := 1; j < 5; j++ {
			if res := -m*w*w*x(j) - k*(x(j+1)-2*x(j)+x(j-1)); math.Abs(res) > 1e-12 {
				t.Errorf("omega %g: residual %g at %d", w, res, j)
			}
		}
	}
	if Decay(2*math.Sqrt(2/1.5)*0.99, 1.5, 2) != 0 {
		t.Error("decay below the cut-off")
	}
	// the travelling wave below the cut-off: omega = 2 sqrt(k/m) sin(q a/2) solves the same equation
	q := 0.7
	w := Lattice(q, 1, m, k)
	if res := -m*w*w + k*(2-2*math.Cos(q)); math.Abs(res) > 1e-12 {
		t.Errorf("lattice residual %g", res)
	}
	h := 1e-6
	if g := (Lattice(q+h, 1, m, k) - Lattice(q-h, 1, m, k)) / (2 * h); math.Abs(g-GroupVelocity(q, 1, m, k)) > 1e-8 {
		t.Errorf("group velocity %g against %g", g, GroupVelocity(q, 1, m, k))
	}
}

func TestRunWritesOut(t *testing.T) {
	dir := t.TempDir()
	var b strings.Builder
	if err := run([]string{"-spectra", "2,5", "-pluck-n", "6", "-pluck-at", "2", "-drive", "1,2.5", "-out", dir}, &b); err != nil {
		t.Fatal(err)
	}
	for _, f := range []string{"modes.csv", "spectrum.csv", "limit.csv", "dispersion.csv", "pluck.csv", "pluck_modes.csv",
		"drive.csv", "summary.json"} {
		data, err := os.ReadFile(filepath.Join(dir, f))
		if err != nil {
			t.Fatal(err)
		}
		if f != "summary.json" && !strings.HasPrefix(string(data), "# chain ") {
			t.Errorf("%s has no command line", f)
		}
	}
	for _, args := range [][]string{{"-ratio", "1"}, {"-pluck-at", "30"}, {"-spectra", "0"}, {"-drive", "-1"}} {
		if err := run(append(args, "-out", dir), &b); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
