package rk4

import (
	"fmt"
	"strings"
)

var vectors = "../../../data/F5/horizons-encke/extract/vectors.csv"

// region comet
func ExampleRun() {
	data, err := ReadVectors(vectors)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println("bodies                  steps  error (km) after 1 y      5 y       10 y")
	for _, b := range [][]string{{"sun"}, {"sun", "jupiter"}, {"sun", "jupiter", "saturn"}} {
		tr := Run(data, Model{Bodies: b}, 0, 1e-12)
		fmt.Printf("%-22s  %5d  %18.0f  %9.0f  %9.0f\n", strings.Join(b, " + "), tr.Steps, tr.Err[36], tr.Err[182], tr.Err[365])
	}
	// Output:
	// bodies                  steps  error (km) after 1 y      5 y       10 y
	// sun                      2121               33967    1298316   42058577
	// sun + jupiter            1618                8418      85538    1446915
	// sun + jupiter + saturn   1425                8104      94404    1448697
}

// endregion

// region lab
func ExampleRun_lab() {
	data, err := ReadVectors(vectors)
	if err != nil {
		fmt.Println(err)
		return
	}
	sjs := []string{"sun", "jupiter", "saturn"}
	all := []string{"sun", "mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
	cases := []struct {
		name string
		m    Model
		tol  float64
	}{
		{"Sun, Jupiter, Saturn", Model{Bodies: sjs}, 1e-12},
		{"eight planets", Model{Bodies: all}, 1e-12},
		{"and jets", Model{Bodies: all, Jets: true}, 1e-12},
		{"and relativity", Model{Bodies: all, Jets: true, Relativity: true}, 1e-12},
		{"tolerance 1e-10", Model{Bodies: all, Jets: true, Relativity: true}, 1e-10},
		{"tolerance 1e-13", Model{Bodies: all, Jets: true, Relativity: true}, 1e-13},
	}
	for _, c := range cases {
		tr := Run(data, c.m, 0, c.tol)
		fmt.Printf("%-21s  %5d steps  %9.0f km\n", c.name, tr.Steps, tr.Err[365])
	}
	for _, h := range []float64{1, 0.5, 0.25, 0.125} {
		tr := Run(data, Model{Bodies: all, Jets: true, Relativity: true}, h, 0)
		fmt.Printf("fixed step %5.3f days  %5d steps  %9.0f km\n", h, tr.Steps, tr.Err[365])
	}
	// Output:
	// Sun, Jupiter, Saturn    1425 steps    1448697 km
	// eight planets           6461 steps      25741 km
	// and jets                6461 steps       1132 km
	// and relativity          6461 steps        114 km
	// tolerance 1e-10         2717 steps      10690 km
	// tolerance 1e-13        10163 steps         13 km
	// fixed step 1.000 days   3650 steps     143763 km
	// fixed step 0.500 days   7300 steps       4589 km
	// fixed step 0.250 days  14600 steps        148 km
	// fixed step 0.125 days  29200 steps          4 km
}

// endregion
