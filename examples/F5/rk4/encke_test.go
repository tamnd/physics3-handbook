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
	planets := []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
	all := append([]string{"sun"}, planets...)
	cases := []struct {
		name string
		m    Model
	}{
		{"Sun, Jupiter, Saturn", Model{Bodies: []string{"sun", "jupiter", "saturn"}}},
		{"eight planets", Model{Bodies: all}},
		{"and jets", Model{Bodies: all, Jets: true}},
		{"and relativity", Model{Bodies: all, Jets: true, Relativity: true}},
	}
	for i, p := range planets {
		b := append([]string{"sun"}, planets[:i]...)
		b = append(b, planets[i+1:]...)
		cases = append(cases, struct {
			name string
			m    Model
		}{"full, without " + p, Model{Bodies: b, Jets: true, Relativity: true}})
	}
	fmt.Println("model                    steps  error (km) after 10 y")
	for _, c := range cases {
		tr := Run(data, c.m, 0, 1e-12)
		fmt.Printf("%-23s  %5d  %9.0f\n", c.name, tr.Steps, tr.Err[365])
	}
	// Output:
	// model                    steps  error (km) after 10 y
	// Sun, Jupiter, Saturn      1425    1448697
	// eight planets             6461      25741
	// and jets                  6461       1132
	// and relativity            6461        114
	// full, without mercury     3083      12557
	// full, without venus       6461     663706
	// full, without earth       6463     732563
	// full, without mars        6463      89524
	// full, without jupiter     6473   43307531
	// full, without saturn      6516      20251
	// full, without uranus      6700       2954
	// full, without neptune     7136       4336
}

// endregion

// region cost
func ExampleRun_cost() {
	data, err := ReadVectors(vectors)
	if err != nil {
		fmt.Println(err)
		return
	}
	planets := []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
	full := Model{Bodies: append([]string{"sun"}, planets...), Jets: true, Relativity: true}
	fmt.Println("step              steps  lost  slopes  error (km) after 10 y")
	for _, tol := range []float64{1e-9, 1e-10, 1e-11, 1e-12, 1e-13, 1e-14} {
		tr := Run(data, full, 0, tol)
		fmt.Printf("tolerance %5.0e  %6d  %4d  %6d  %9.0f\n", tol, tr.Steps, tr.Lost, 12*(tr.Steps+tr.Lost), tr.Err[365])
	}
	for _, h := range []float64{1, 0.5, 0.25, 0.125, 0.0625} {
		tr := Run(data, full, h, 0)
		fmt.Printf("fixed %6.4f d   %6d  %4d  %6d  %9.0f\n", h, tr.Steps, 0, 4*tr.Steps, tr.Err[365])
	}
	// Output:
	// step              steps  lost  slopes  error (km) after 10 y
	// tolerance 1e-09    1803    28   21972      89343
	// tolerance 1e-10    2717     5   32664      10690
	// tolerance 1e-11    4158     2   49920       1125
	// tolerance 1e-12    6461     1   77544        114
	// tolerance 1e-13   10163     1  121968         13
	// tolerance 1e-14   15985     2  191844          3
	// fixed 1.0000 d     3650     0   14600     143763
	// fixed 0.5000 d     7300     0   29200       4589
	// fixed 0.2500 d    14600     0   58400        148
	// fixed 0.1250 d    29200     0  116800          4
	// fixed 0.0625 d    58400     0  233600          2
}

// endregion
