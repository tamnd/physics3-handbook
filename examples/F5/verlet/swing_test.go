package verlet

import (
	"encoding/csv"
	"errors"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"
	"strings"
	"testing"
)

// readGyro reads a gyroscope record from a CSV file: the time in s from the
// first column, and the rate in rad/s from the column col, counted from 0.
// The first row holds the names of the columns.
func readGyro(path string, col int) (t, w []float64, err error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, nil, err
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		return nil, nil, err
	}
	if len(rows) < 2 {
		return nil, nil, errors.New("the file holds no readings")
	}
	for _, r := range rows[1:] {
		if col >= len(r) {
			return nil, nil, fmt.Errorf("row %v has no column %d", r, col)
		}
		a, err1 := strconv.ParseFloat(strings.TrimSpace(r[0]), 64)
		b, err2 := strconv.ParseFloat(strings.TrimSpace(r[col]), 64)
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

// Swing analyses the record t, w of a pendulum of length L, in m, that is held
// still and then let go from rest, and prints the results to out. The swing
// starts at the first reading of more than 0.5 rad/s. The readings up to
// 0.095 s before it give the bias and the noise.
func Swing(out io.Writer, t, w []float64, L float64) error {
	const g = 9.81
	w0 := math.Sqrt(g / L) // omega0 in 1/s
	start := -1
	for i := range w {
		if math.Abs(w[i]) > 0.5 {
			start = i
			break
		}
	}
	if start < 0 {
		return errors.New("no reading above 0.5 rad/s: is this the axis of the swing?")
	}
	var sum, sum2 float64
	n := 0
	for i := range t {
		if t[i] < t[start]-0.095 {
			sum, sum2, n = sum+w[i], sum2+w[i]*w[i], n+1
		}
	}
	if n < 10 {
		return errors.New("too few readings before the swing: hold the phone still for a second first")
	}
	bias := sum / float64(n)
	fmt.Fprintf(out, "swing starts at %.2f s; bias %.4f rad/s, noise %.4f rad/s\n",
		t[start], bias, math.Sqrt(sum2/float64(n)-bias*bias))
	r := make([]float64, len(w)) // the rate less the bias
	for i := range w {
		r[i] = w[i] - bias
	}
	// the turning points: the rate crosses 0, placed by a straight line;
	// area[k] is the angle swept from turning point k to k+1, by the trapezoid rule
	var turns, area []float64
	acc := 0.0
	for i := 1; i < len(t); i++ {
		if t[i] <= t[start] {
			continue
		}
		dt := t[i] - t[i-1]
		if r[i-1] != 0 && (r[i-1] > 0) != (r[i] > 0) {
			s := t[i-1] + dt*r[i-1]/(r[i-1]-r[i])
			acc += r[i-1] * (s - t[i-1]) / 2
			if len(turns) > 0 {
				area = append(area, acc)
			}
			turns = append(turns, s)
			acc = r[i] * (t[i] - s) / 2
			continue
		}
		acc += (r[i-1] + r[i]) / 2 * dt
	}
	if len(turns) < 3 {
		return errors.New("fewer than 3 turning points: let the phone swing for longer")
	}
	small := 2 * math.Pi / w0
	fmt.Fprintf(out, "%d turning points; small-swing period %.4f s\n", len(turns), small)
	fmt.Fprintln(out, "period  starts (s)  amplitude (deg)  measured (s)  leapfrog (s)  AGM (s)")
	var dsum, dsum2 float64
	m := 0
	for k := 0; k+2 < len(turns); k += 2 {
		amp := (math.Abs(area[k]) + math.Abs(area[k+1])) / 4 // half of each sweep, averaged
		meas := turns[k+2] - turns[k]
		lf := LeapfrogPeriod(amp, 0.001) / w0
		d := meas - lf
		dsum, dsum2, m = dsum+d, dsum2+d*d, m+1
		if k%10 == 0 {
			fmt.Fprintf(out, "%6d  %10.3f  %15.2f  %12.4f  %12.4f  %7.4f\n",
				k/2+1, turns[k], amp*180/math.Pi, meas, lf, ExactPeriod(amp)/w0)
		}
	}
	mean := dsum / float64(m)
	fmt.Fprintf(out, "measured - leapfrog over %d periods: mean %.5f s, sd %.5f s\n",
		m, mean, math.Sqrt(dsum2/float64(m)-mean*mean))
	return nil
}

func Example_swing() {
	t, w, err := readGyro("../../../data/F5/phone-pendulum/extract/gyro.csv", 1)
	if err != nil {
		fmt.Println(err)
		return
	}
	if err := Swing(os.Stdout, t, w, 0.75); err != nil {
		fmt.Println(err)
	}
	// Output:
	// swing starts at 1.04 s; bias 0.0022 rad/s, noise 0.0097 rad/s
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

// TestMySwing analyses your own record of lab:ham-large-swing. Run it from
// the folder examples as
//
//	SWING_FILE=/path/to/record.csv SWING_L=0.74 SWING_COL=3 go test ./F5/verlet -run TestMySwing -v
//
// SWING_L is the length of the pendulum in m. SWING_COL is the column of the
// rate about the axis of the swing, counted from 0, with the time in column 0;
// it is 1 if it is not set. Without SWING_FILE the test is skipped.
func TestMySwing(t *testing.T) {
	path := os.Getenv("SWING_FILE")
	if path == "" {
		t.Skip("set SWING_FILE to the CSV file of your run")
	}
	L, err := strconv.ParseFloat(os.Getenv("SWING_L"), 64)
	if err != nil || L <= 0 {
		t.Fatal("set SWING_L to the length of your pendulum in m")
	}
	col := 1
	if s := os.Getenv("SWING_COL"); s != "" {
		if col, err = strconv.Atoi(s); err != nil || col < 1 {
			t.Fatal("SWING_COL must be a column number of 1 or more")
		}
	}
	ts, ws, err := readGyro(path, col)
	if err != nil {
		t.Fatal(err)
	}
	var b strings.Builder
	if err := Swing(&b, ts, ws, L); err != nil {
		t.Fatal(err)
	}
	t.Log("\n" + b.String())
}

// endregion
