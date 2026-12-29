package linsolve

import (
	"fmt"
	"math"
	"math/rand/v2"
	"os"
	"strconv"
	"strings"
	"testing"
)

// The network of the lab: the battery between node a and the ground g, and six resistors among a, b, c, d and g.
// The unknowns are the voltages of b, c and d.
var labNominal = []float64{1000, 2200, 4700, 3300, 1500, 1000} // ohms: a-b, a-c, b-c, b-d, c-d, d-g

// region labsolve
// network gives the three balances of current at b, c and d, as a matrix of conductances and a right side, for the
// resistances r (ohms) and the voltage va of node a. A meter of input resistance rm on node k (0, 1, 2 for b, c, d)
// adds a path to the ground there; pass k = -1 for none. The burden rs of an ammeter in series with the resistor
// d-g adds to it.
func network(r []float64, va float64, k int, rm, rs float64) ([][]float64, []float64) {
	g := make([]float64, 6)
	for i := range g {
		g[i] = 1 / r[i]
	}
	g[5] = 1 / (r[5] + rs)
	a := [][]float64{
		{g[0] + g[2] + g[3], -g[2], -g[3]},
		{-g[2], g[1] + g[2] + g[4], -g[4]},
		{-g[3], -g[4], g[3] + g[4] + g[5]},
	}
	if k >= 0 {
		a[k][k] += 1 / rm
	}
	return a, []float64{g[0] * va, g[1] * va, 0}
}

// nodeVoltages solves the balances for the voltages of b, c and d.
func nodeVoltages(r []float64, va float64, k int, rm, rs float64) []float64 {
	v, _ := Solve(network(r, va, k, rm, rs))
	return v
}

// endregion

// region labdesign
// Example_labDesign works out, before the network is built, how far the measured voltages may differ from the
// predicted ones for each cause, with the nominal resistances and a battery of 3.1 V.
func Example_labDesign() {
	const va = 3.1
	v0 := nodeVoltages(labNominal, va, -1, 0, 0)
	worst := func(scale float64) []float64 { // every sign pattern of a change scale*R in each of the six resistors
		w := make([]float64, 3)
		r := make([]float64, 6)
		for s := 0; s < 64; s++ {
			for i := range r {
				d := scale
				if s>>i&1 == 1 {
					d = -scale
				}
				r[i] = labNominal[i] * (1 + d)
			}
			for k, v := range nodeVoltages(r, va, -1, 0, 0) {
				w[k] = math.Max(w[k], math.Abs(v-v0[k]))
			}
		}
		return w
	}
	fmt.Printf("predicted V_b, V_c, V_d: %.3f %.3f %.3f V\n", v0[0], v0[1], v0[2])
	g, _ := network(labNominal, va, -1, 0, 0)
	kappa, _ := Cond(g)
	fmt.Printf("condition number of the conductances: %.1f\n", kappa)
	t := worst(0.05)
	fmt.Printf("5 percent resistors, worst case: %.0f %.0f %.0f mV\n", 1000*t[0], 1000*t[1], 1000*t[2])
	t = worst(0.001)
	fmt.Printf("resistances read to 0.1 percent, worst case: %.1f %.1f %.1f mV\n", 1000*t[0], 1000*t[1], 1000*t[2])
	fmt.Print("10 Mohm meter on the node:")
	for k := 0; k < 3; k++ {
		fmt.Printf(" %.2f", 1000*(v0[k]-nodeVoltages(labNominal, va, k, 10e6, 0)[k]))
	}
	fmt.Println(" mV")
	i := (va-v0[0])/labNominal[0] + (va-v0[1])/labNominal[1]
	fmt.Printf("battery current %.2f mA, sag across 0.3 ohm %.2f mV\n", 1000*i, 1000*0.3*i)
	i0 := 1000 * v0[2] / labNominal[5]
	i1 := 1000 * nodeVoltages(labNominal, va, -1, 0, 10)[2] / (labNominal[5] + 10)
	fmt.Printf("current in d-g %.3f mA, with a 10 ohm ammeter %.3f mA (%.1f percent less)\n", i0, i1, 100*(1-i1/i0))
	// Output:
	// predicted V_b, V_c, V_d: 2.538 1.993 1.065 V
	// condition number of the conductances: 4.5
	// 5 percent resistors, worst case: 53 76 71 mV
	// resistances read to 0.1 percent, worst case: 1.0 1.5 1.4 mV
	// 10 Mohm meter on the node: 0.18 0.19 0.07 mV
	// battery current 1.07 mA, sag across 0.3 ohm 0.32 mV
	// current in d-g 1.065 mA, with a 10 ohm ammeter 1.061 mA (0.3 percent less)
}

// endregion

// region labsimulate
// Example_labSimulate makes the SIMULATED readings of the lab. It draws the true resistances within 5 percent of
// the nominal ones, and reads them, the voltages and the current with a model of a 6000-count meter: gain errors
// on each range, a 10 MΩ input, a 10 Ω burden on the 6 mA range, and the last count rounded. Two cells of 1.56 V
// with 0.15 Ω each make the battery.
func Example_labSimulate() {
	rng := rand.New(rand.NewPCG(8, 6))
	read := func(x, gain, step float64) float64 { // gain error, then round to the count, with a jitter of half a count
		return math.Round((x*(1+gain))/step+rng.Float64()-0.5) * step
	}
	const emf, rint, rm, burden = 3.12, 0.30, 10e6, 10.0
	r := make([]float64, 6)
	fmt.Print("R measured (ohm):")
	for i, n := range labNominal {
		r[i] = n * (1 + 0.1*(rng.Float64()-0.5))
		fmt.Printf(" %.0f", read(r[i], -0.003, 1))
	}
	fmt.Println()
	// with the battery in the network, its terminal voltage sags by rint times the current it gives
	terminal := func(rs float64) float64 {
		va := emf
		for it := 0; it < 50; it++ {
			v := nodeVoltages(r, va, -1, 0, rs)
			i := (va-v[0])/r[0] + (va-v[1])/r[1]
			va = emf - rint*i
		}
		return va
	}
	va := terminal(0)
	fmt.Printf("V_a measured (V): %.3f\n", read(va*rm/(rm+rint), 0.0015, 0.001))
	fmt.Print("V_b, V_c, V_d measured (V):")
	for k := 0; k < 3; k++ {
		fmt.Printf(" %.3f", read(nodeVoltages(r, va, k, rm, 0)[k], 0.0015, 0.001))
	}
	fmt.Println()
	vs := terminal(burden)
	v := nodeVoltages(r, vs, -1, 0, burden)
	fmt.Printf("current in d-g with the ammeter in series (mA): %.3f\n", read(1000*v[2]/(r[5]+burden), 0.002, 0.001))
	// Output:
	// R measured (ohm): 992 2165 4810 3227 1483 999
	// V_a measured (V): 3.124
	// V_b, V_c, V_d measured (V): 2.558 2.012 1.082
	// current in d-g with the ammeter in series (mA): 1.078
}

// endregion

// region lab
// Example_lab predicts the voltages from the SIMULATED readings of Example_labSimulate, once with the nominal
// resistances and once with the measured ones, and the current in d-g with and without the burden of the ammeter.
func Example_lab() {
	meas := []float64{992, 2165, 4810, 3227, 1483, 999} // ohms, each resistor out of the network
	va := 3.124                                         // volts, across the battery in the network
	vm := []float64{2.558, 2.012, 1.082}                // volts at b, c and d
	im := 1.078                                         // mA in d-g, with the ammeter in series
	nom := nodeVoltages(labNominal, va, -1, 0, 0)
	got := nodeVoltages(meas, va, -1, 0, 0)
	for k, name := range []string{"b", "c", "d"} {
		fmt.Printf("V_%s: measured %.3f, nominal R %.3f (%+.1f mV), measured R %.3f (%+.1f mV)\n", name, vm[k],
			nom[k], 1000*(nom[k]-vm[k]), got[k], 1000*(got[k]-vm[k]))
	}
	i0 := 1000 * nodeVoltages(meas, va, -1, 0, 0)[2] / meas[5]
	i1 := 1000 * nodeVoltages(meas, va, -1, 0, 10)[2] / (meas[5] + 10)
	fmt.Printf("I_dg: measured %.3f mA, predicted %.3f without the burden, %.3f with 10 ohm\n", im, i0, i1)
	// Output:
	// V_b: measured 2.558, nominal R 2.558 (-0.5 mV), measured R 2.558 (+0.0 mV)
	// V_c: measured 2.012, nominal R 2.009 (-3.2 mV), measured R 2.012 (+0.5 mV)
	// V_d: measured 1.082, nominal R 1.073 (-8.6 mV), measured R 1.083 (+0.9 mV)
	// I_dg: measured 1.078 mA, predicted 1.084 without the burden, 1.080 with 10 ohm
}

// endregion

// region mynetwork
// TestMyNetwork compares your own readings of lab:lin-resistor-network with the predictions. Run it from the folder
// examples as
//
//	NET_R="992 2165 4810 3227 1483 999" NET_V="3.124 2.558 2.012 1.082" NET_I=1.078 NET_RS=10 \
//	    go test ./F5/linsolve -run TestMyNetwork -v
//
// NET_R holds the six resistances in ohms, measured out of the network, in the order a-b, a-c, b-c, b-d, c-d, d-g.
// NET_V holds V_a, V_b, V_c and V_d in volts, read against g with the battery in the network. NET_I is the current
// in d-g in mA and NET_RS the burden of the ammeter in ohms; both may be left out. Without NET_R the test is skipped.
func TestMyNetwork(t *testing.T) {
	nums := func(name string, n int) []float64 {
		f := strings.Fields(os.Getenv(name))
		if len(f) != n {
			t.Fatalf("%s must hold %d numbers, not %d", name, n, len(f))
		}
		x := make([]float64, n)
		for i, s := range f {
			v, err := strconv.ParseFloat(s, 64)
			if err != nil || v <= 0 {
				t.Fatalf("%s: %q is not a positive number", name, s)
			}
			x[i] = v
		}
		return x
	}
	if os.Getenv("NET_R") == "" {
		t.Skip("set NET_R and NET_V to your readings")
	}
	r, v := nums("NET_R", 6), nums("NET_V", 4)
	nom := nodeVoltages(labNominal, v[0], -1, 0, 0)
	got := nodeVoltages(r, v[0], -1, 0, 0)
	var b strings.Builder
	for k, name := range []string{"b", "c", "d"} {
		fmt.Fprintf(&b, "V_%s: measured %.3f, nominal R %.3f (%+.1f mV), measured R %.3f (%+.1f mV)\n", name,
			v[k+1], nom[k], 1000*(nom[k]-v[k+1]), got[k], 1000*(got[k]-v[k+1]))
	}
	if os.Getenv("NET_I") != "" {
		im := nums("NET_I", 1)[0]
		rs := 0.0
		if os.Getenv("NET_RS") != "" {
			rs = nums("NET_RS", 1)[0]
		}
		i0 := 1000 * got[2] / r[5]
		i1 := 1000 * nodeVoltages(r, v[0], -1, 0, rs)[2] / (r[5] + rs)
		fmt.Fprintf(&b, "I_dg: measured %.3f mA, predicted %.3f without the burden, %.3f with %g ohm\n", im, i0, i1, rs)
	}
	t.Log("\n" + b.String())
}

// endregion
