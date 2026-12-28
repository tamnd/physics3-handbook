package verlet

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"strconv"
)

// readGyro reads the columns t_s and w_rad_s of a gyroscope record.
func readGyro(path string) (t, w []float64, err error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	for _, r := range rows[1:] {
		a, err1 := strconv.ParseFloat(r[0], 64)
		b, err2 := strconv.ParseFloat(r[1], 64)
		if err1 != nil || err2 != nil {
			return nil, nil, fmt.Errorf("bad row %v", r)
		}
		t, w = append(t, a), append(w, b)
	}
	return t, w, nil
}

// region period

// LeapfrogPeriod returns the period of the pendulum p²/2 - cos q released at
// rest from the angle a, in units of 1/omega0. It runs the leapfrog with the
// step h until q first crosses 0, places the crossing by a straight line
// between the two steps, and takes four times that quarter period.
func LeapfrogPeriod(a, h float64) float64 {
	q, p := []float64{a}, []float64{0}
	t := 0.0
	for {
		q0 := q[0]
		Leapfrog(Pendulum, q, p, h)
		if q[0] <= 0 {
			return 4 * (t + h*q0/(q0-q[0]))
		}
		t += h
	}
}

// ExactPeriod returns the same period from the arithmetic-geometric mean:
// 2 pi / AGM(1, cos(a/2)).
func ExactPeriod(a float64) float64 {
	x, y := 1.0, math.Cos(a/2)
	for math.Abs(x-y) > 1e-15 {
		x, y = (x+y)/2, math.Sqrt(x*y)
	}
	return 2 * math.Pi / x
}

// endregion

// region swing

func Example_swing() {
	t, w, err := readGyro("../../../data/F5/phone-pendulum/extract/gyro.csv")
	if err != nil {
		fmt.Println(err)
		return
	}
	const L, g = 0.75, 9.81
	w0 := math.Sqrt(g / L) // omega0 in 1/s
	// the phone hangs still before 0.95 s: the mean there is the bias
	var sum, sum2 float64
	n := 0
	for i := range t {
		if t[i] < 0.95 {
			sum, sum2, n = sum+w[i], sum2+w[i]*w[i], n+1
		}
	}
	bias := sum / float64(n)
	fmt.Printf("bias %.4f rad/s, noise %.4f rad/s\n", bias, math.Sqrt(sum2/float64(n)-bias*bias))
	for i := range w {
		w[i] -= bias
	}
	// the turning points: the rate crosses 0, placed by a straight line;
	// area[k] is the angle swept from turning point k to k+1, by the trapezoid rule
	var turns, area []float64
	acc := 0.0
	for i := 1; i < len(t); i++ {
		if t[i] < 1.05 {
			continue
		}
		dt := t[i] - t[i-1]
		if w[i-1] != 0 && (w[i-1] > 0) != (w[i] > 0) {
			s := t[i-1] + dt*w[i-1]/(w[i-1]-w[i])
			acc += w[i-1] * (s - t[i-1]) / 2
			if len(turns) > 0 {
				area = append(area, acc)
			}
			turns = append(turns, s)
			acc = w[i] * (t[i] - s) / 2
			continue
		}
		acc += (w[i-1] + w[i]) / 2 * dt
	}
	small := 2 * math.Pi / w0
	fmt.Printf("%d turning points; small-swing period %.4f s\n", len(turns), small)
	fmt.Println("period  starts (s)  amplitude (deg)  measured (s)  leapfrog (s)  AGM (s)")
	var dsum, dsum2 float64
	m := 0
	for k := 0; k+2 < len(turns); k += 2 {
		amp := (math.Abs(area[k]) + math.Abs(area[k+1])) / 4 // half of each sweep, averaged
		meas := turns[k+2] - turns[k]
		lf := LeapfrogPeriod(amp, 0.001) / w0
		d := meas - lf
		dsum, dsum2, m = dsum+d, dsum2+d*d, m+1
		if k%10 == 0 {
			fmt.Printf("%6d  %10.3f  %15.2f  %12.4f  %12.4f  %7.4f\n",
				k/2+1, turns[k], amp*180/math.Pi, meas, lf, ExactPeriod(amp)/w0)
		}
	}
	mean := dsum / float64(m)
	fmt.Printf("measured - leapfrog over %d periods: mean %.5f s, sd %.5f s\n",
		m, mean, math.Sqrt(dsum2/float64(m)-mean*mean))
	// Output:
	// bias 0.0022 rad/s, noise 0.0097 rad/s
	// 59 turning points; small-swing period 1.7373 s
	// period  starts (s)  amplitude (deg)  measured (s)  leapfrog (s)  AGM (s)
	//      1       2.025            89.55        2.0481        2.0470   2.0470
	//      6      12.227            87.50        2.0305        2.0306   2.0306
	//     11      22.349            85.48        2.0135        2.0152   2.0152
	//     16      32.394            83.54        2.0020        2.0009   2.0009
	//     21      42.373            81.69        1.9878        1.9878   1.9878
	//     26      52.286            79.85        1.9760        1.9751   1.9751
	// measured - leapfrog over 29 periods: mean 0.00004 s, sd 0.00082 s
}

// endregion
