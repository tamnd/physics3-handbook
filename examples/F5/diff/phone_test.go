package diff

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"strconv"
)

// readPush returns the column a_mps2 of the simulated phone push, one
// acceleration every 0.01 s.
func readPush(path string) ([]float64, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, err
	}
	a := make([]float64, 0, len(rows))
	for _, r := range rows[1:] {
		v, err := strconv.ParseFloat(r[1], 64)
		if err != nil {
			return nil, err
		}
		a = append(a, v)
	}
	return a, nil
}

// meanSD returns the mean and the standard deviation of x.
func meanSD(x []float64) (float64, float64) {
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	s := 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	return m, math.Sqrt(s / float64(len(x)-1))
}

// region phoneexample
func Example_phonePush() {
	a, err := readPush("../../../data/F5/phone-push/extract/push.csv")
	if err != nil {
		fmt.Println(err)
		return
	}
	const dt = 0.01
	// the phone is at rest before 0.95 s and after 1.70 s
	quiet := func(i int) bool { return i < 95 || i >= 170 }
	var rest []float64
	for i, v := range a {
		if quiet(i) {
			rest = append(rest, v)
		}
	}
	off, sigma := meanSD(rest)
	fmt.Printf("offset %.4f m/s², noise %.4f m/s²\n", off, sigma)
	for _, k := range []int{1, 4, 16} {
		h := float64(k) * dt
		jerk := func(j int) float64 { return (a[j+k] - a[j-k]) / (2 * h) }
		var noise []float64
		push, stop := 0.0, 0.0
		for j := k; j+k < len(a); j++ {
			switch {
			case quiet(j-k) && quiet(j+k) && quiet(j):
				noise = append(noise, jerk(j))
			case j < 140:
				push = max(push, jerk(j))
			default:
				stop = max(stop, jerk(j))
			}
		}
		_, sj := meanSD(noise)
		fmt.Printf("h = %.2f s: noise %.3f (predicted %.3f), push %.0f, stop %.1f m/s³\n",
			h, sj, sigma/(math.Sqrt2*h), push, stop)
	}
	// the free slide, read off the record: from 1.16 s to the last reading before the stop at 1.62 s
	dec, _ := meanSD(a[116:163])
	dec = off - dec
	tp, ts := 1.16, 1.625 // the stop lies between the readings at 1.62 s and 1.63 s
	v := dec * (ts - tp)
	fmt.Printf("deceleration %.3f m/s², speed at %.2f s %.3f m/s, slide %.3f m\n", dec, tp, v, v*(ts-tp)/2)
	// Output:
	// offset 0.0163 m/s², noise 0.0314 m/s²
	// h = 0.01 s: noise 2.140 (predicted 2.223), push 410, stop 124.9 m/s³
	// h = 0.04 s: noise 0.548 (predicted 0.556), push 218, stop 31.5 m/s³
	// h = 0.16 s: noise 0.140 (predicted 0.139), push 55, stop 7.9 m/s³
	// deceleration 2.451 m/s², speed at 1.16 s 1.140 m/s, slide 0.265 m
}

// endregion
