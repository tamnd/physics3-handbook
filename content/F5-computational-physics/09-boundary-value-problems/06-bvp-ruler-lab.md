---
title: "Lab: the tones of a ruler"
---

@sec:bvp-beam predicts that the first tone of a clamped ruler falls as $1/L^2$. This lab tests that with a steel ruler, a table and the microphone of a phone. A real clamp is not perfect: the table edge and the hand that holds the ruler let it bend a little inside the clamp, so the ruler moves as if it were a little longer than the length you measure. The lab finds that extra length from the readings. The readings printed here are simulated, not measured. With your own ruler, replace them with your readings.

::: lab lab:bvp-ruler-tones (The tones of a ruler) {kind=home kit=phone}
*Goal.* Measure the first tone of a ruler clamped on a table edge for eight free lengths from 5 to 12 cm. Fit the law $f = K/(L + \delta)^2$ of a beam with a clamp offset $\delta$, and compare $K$ with @eq:bvp-beam-f.

*Kit.* A steel ruler 30 cm long. A table with a firm, square edge, and a heavy book or a small clamp. A phone with phyphox [@staacks2018]. A caliper or a micrometer to measure the thickness of the ruler, if you have one. A pencil, and a computer with Go.

*Steps.*

1. Measure the thickness $t$ of the ruler in three places, if you can, and take the mean.
2. Mark the ruler at 5, 6, 7, 8, 9, 10, 11 and 12 cm from its end.
3. Lay the ruler flat on the table with the 5 cm mark exactly on the edge. Press the part on the table down hard, close to the edge, with the clamp, or with the book and one hand. The other hand plucks, so start the phone (step 4) before you pluck.
4. Work in a quiet room. In phyphox, open "Audio Autocorrelation", which shows the frequency of a steady tone, and start it. Hold or prop the phone with its microphone close to the free end, 2 to 5 cm to the side of it, not under it, where the ruler would hit it.
5. Press the free end down and let it go: by at most 2 mm at 5 to 7 cm, and by up to 5 mm at 8 to 12 cm. The tone dies within about a second, and autocorrelation needs a few periods inside its window, so read the frequency at once, or pause the plot right after the pluck and read it then. "Audio Scope" records the sound itself, and you can count the periods on it. Do this three times, and take the mean. If the three readings differ by more than 2 percent, press the clamp harder and repeat.
6. Check each reading. A thin strip sends out low tones weakly, and the microphone of a phone picks up little below about 100 Hz, so at the long lengths the phone may read the slap on the table or the second mode. A reading about 6 times too high is the second mode. A reading of 50 or 60 Hz that stays when the ruler is still is a hum from a fridge, a fan or a lamp nearby, not the ruler. If you cannot get the tones at 11 and 12 cm, use 4 to 10 cm, and press the end down by at most 1 mm at 4 cm.
7. Repeat steps 3 to 6 for the other marks.
8. Run `TestMyRuler` with your lengths and tones, as described below.

::: safety
Keep your face away from the free end of the ruler, and press it down no further than step 5 says, never more than 5 mm: pressed further, a short steel ruler stays bent, it can snap back hard, and its corners are sharp. Fix the clamp so that it cannot slip off the table, and keep the phone out of the path of the ruler.
:::
:::

## The clamp offset

For an ideal clamp @eq:bvp-beam-f gives $f = K/L^2$, so $fL^2$ should be the same for every length. For the simulated readings below it is not: it grows from 6648 Hz cm$^2$ at 5 cm to 7286 at 12 cm. A short ruler is the more sensitive to a clamp that gives way, since the same extra length is a larger part of it. Suppose the clamp acts as if it added a length $\delta$. Then
$$ \frac{1}{\sqrt f} = \frac{L + \delta}{\sqrt K} , $$ {#eq:bvp-ruler-line}
a straight line in $L$, with the slope $1/\sqrt K$, which crosses the axis at $L = -\delta$. A fit by least squares, as in @sec:lin-least-squares, gives both. `rulerFit` fits the line and turns its slope $s$ and intercept $c$ into $K = 1/s^2$ and $\delta = c/s$, with their standard errors from the scatter of the points about the line:

```go file=examples/F5/eigen/lab_test.go region=rulerfit
// rulerFit fits the line 1/sqrt(f) = (L + delta)/sqrt(K) to the free lengths
// l, in cm, and the tones f, in Hz, by least squares, and returns K in Hz cm²,
// the clamp offset delta in cm, and their standard errors from the scatter
// about the line.
func rulerFit(l, f []float64) (k, delta, dk, ddelta float64) {
    n := float64(len(l))
    var sx, sy, sxx, sxy float64
    for i := range l {
        y := 1 / math.Sqrt(f[i])
        sx, sy, sxx, sxy = sx+l[i], sy+y, sxx+l[i]*l[i], sxy+l[i]*y
    }
    dd := n*sxx - sx*sx
    s := (n*sxy - sx*sy) / dd // the slope 1/sqrt(K)
    c := (sy - s*sx) / n      // the intercept delta/sqrt(K)
    var r2, sl float64
    for i := range l {
        r := 1/math.Sqrt(f[i]) - s*l[i] - c
        r2 += r * r
    }
    sig := math.Sqrt(r2 / (n - 2)) // the scatter of 1/sqrt(f) about the line
    k, delta = 1/(s*s), c/s
    for i := range l {
        sl += (l[i] + delta) * (l[i] + delta)
    }
    // the errors of the slope and the intercept are correlated; for delta
    // = c/s they combine into the sum of (L + delta)²
    dk = 2 * k * sig * math.Sqrt(n/dd) / s
    ddelta = sig / s * math.Sqrt(sl/dd)
    return k, delta, dk, ddelta
}
```

The errors of the slope and of the intercept are correlated, since both come from the same points. For $\delta = c/s$ they combine into the sum of $(L + \delta)^2$ in the code, the distance of the points from the place where the line crosses the axis.

## Simulated readings and the fit

`Example_rulerSimulate` makes the readings. It takes a ruler with $K = 7800$ Hz cm$^2$, 2 percent below the 7969 Hz cm$^2$ that `Example_ruler` gives, as a slightly thinner ruler would have, and a clamp that adds $\delta = 0.4$ cm. Each length is set with an error of 0.5 mm, and each tone is read with an error of 0.5 percent, both drawn from a normal distribution with a fixed seed:

```go file=examples/F5/eigen/lab_test.go region=rulersimulate
// Example_rulerSimulate makes the SIMULATED readings of the lab: a ruler with
// K = 7800 Hz cm² that the clamp lets move as if it were 0.4 cm longer, set
// to free lengths read to 0.5 mm, and its tone read from the phone to
// 0.5 percent.
func Example_rulerSimulate() {
    rng := rand.New(rand.NewPCG(9, 2033))
    const k, delta = 7800.0, 0.4
    fmt.Print("L (cm), f (Hz):")
    for l := 5.0; l <= 12; l++ {
        lt := l + 0.05*rng.NormFloat64()
        f := k / ((lt + delta) * (lt + delta)) * (1 + 0.005*rng.NormFloat64())
        fmt.Printf(" %.0f %.1f,", l, f)
    }
    fmt.Println()
    // Output:
    // L (cm), f (Hz): 5 265.9, 6 189.1, 7 139.6, 8 108.1, 9 89.2, 10 72.2, 11 59.2, 12 50.6,
}
```

`Example_rulerLab` fits them:

```go file=examples/F5/eigen/lab_test.go region=rulerlab
// Example_rulerLab fits the SIMULATED readings of Example_rulerSimulate. The
// product f L² would be K for an ideal clamp; it creeps up with L because the
// clamp adds delta to every length. From K the thickness of the ruler
// follows, with the E and rho of stainless steel and b1 = 1.8751.
func Example_rulerLab() {
    l := []float64{5, 6, 7, 8, 9, 10, 11, 12}                          // cm
    f := []float64{265.9, 189.1, 139.6, 108.1, 89.2, 72.2, 59.2, 50.6} // Hz
    fmt.Print("f L^2 (Hz cm^2):")
    for i := range l {
        fmt.Printf(" %.0f", f[i]*l[i]*l[i])
    }
    fmt.Println()
    k, delta, dk, dd := rulerFit(l, f)
    fmt.Printf("K = %.0f +- %.0f Hz cm^2, delta = %.2f +- %.2f cm\n", k, dk, delta, dd)
    const e, rho, b1 = 193e9, 7930.0, 1.8751040687
    t := k * 1e-4 * 2 * math.Pi / (b1 * b1 * math.Sqrt(e/(12*rho)))
    fmt.Printf("thickness from K: %.3f mm\n", 1000*t)
    fmt.Printf("predicted at 20 cm: %.1f Hz\n", k/((20+delta)*(20+delta)))
    // Output:
    // f L^2 (Hz cm^2): 6648 6808 6840 6918 7225 7220 7163 7286
    // K = 7820 +- 126 Hz cm^2, delta = 0.44 +- 0.07 cm
    // thickness from K: 0.981 mm
    // predicted at 20 cm: 18.7 Hz
}
```

The fit gives $K = 7820 \pm 126$ Hz cm$^2$ and $\delta = 0.44 \pm 0.07$ cm, within one standard error of the values the simulation used. The points scatter about the line by about 1 percent in $f$. That is what the errors lead one to expect. An error of 0.5 mm in a length of 5 to 12 cm moves the tone by 1.9 to 0.8 percent, since $f$ goes as the inverse square of the length. A fit that forces $\delta = 0$ gives $K = 7113$ Hz cm$^2$, 9 percent low, and its line misses the tone at 5 cm by 7 percent, far outside the errors. So the clamp offset is needed, and the readings measure it.

::: figure fig:bvp-lab {fig=f5-09-lab width=1}
The tones of a ruler. (a) The ruler on the edge of a table, pressed down near the edge, with the free length $L$. The clamp lets the ruler bend a little inside it, as if it were longer by $\delta$. Not to scale: $\delta$ is drawn far larger than it is. (b) $fL^2$ against $L$ for the simulated readings (dots). For an ideal clamp it would be the same at every length. The fit with $\delta = 0$ gives the constant 7113 Hz cm$^2$ (dashed), which lies above the readings at the short lengths and below them at the long ones. The fit @eq:bvp-ruler-line, with $\delta = 0.44$ cm, gives $fL^2 = KL^2/(L + \delta)^2$ (accent), which follows the trend.
:::

From $K$, @eq:bvp-beam-f gives the thickness of the ruler, if its steel has the $E$ and $\rho$ of the example: 0.98 mm. A caliper tests that. If the measured thickness is, say, 0.95 mm, the formula gives $K = 7571$ Hz cm$^2$, 3 percent below the fit. Then $E$ of this steel would be 7 percent higher than 193 GPa, or $b_1$, the ruler or the clamp are not exactly as the model assumes. The lab tests the law $1/L^2$ well, and the constant only as well as $E$, $\rho$ and $t$ are known.

## Your own readings

`TestMyRuler` fits your readings and prints, for each length, how far your tone lies from the line:

```go file=examples/F5/eigen/lab_test.go region=myruler
// TestMyRuler fits your own readings of lab:bvp-ruler-tones. Run it from the
// folder examples as
//
//  RULER_L="5 6 7 8 9 10 11 12" RULER_F="265.9 189.1 139.6 108.1 89.2 72.2 59.2 50.6" \
//      go test ./F5/eigen -run TestMyRuler -v
//
// RULER_L holds the free lengths in cm and RULER_F the tones in Hz, in the
// same order; at least three of each. RULER_T, the thickness of the ruler in
// mm, may be added to compare K with the formula for stainless steel. Without
// RULER_L the test is skipped.
func TestMyRuler(t *testing.T) {
    if os.Getenv("RULER_L") == "" {
        t.Skip("set RULER_L and RULER_F to your readings")
    }
    nums := func(name string) []float64 {
        var x []float64
        for _, s := range strings.Fields(os.Getenv(name)) {
            v, err := strconv.ParseFloat(s, 64)
            if err != nil || v <= 0 {
                t.Fatalf("%s: %q is not a positive number", name, s)
            }
            x = append(x, v)
        }
        return x
    }
    l, f := nums("RULER_L"), nums("RULER_F")
    if len(l) != len(f) || len(l) < 3 {
        t.Fatalf("RULER_L and RULER_F must hold the same number of readings, at least 3; they hold %d and %d",
            len(l), len(f))
    }
    k, delta, dk, dd := rulerFit(l, f)
    var b strings.Builder
    fmt.Fprintf(&b, "K = %.0f +- %.0f Hz cm^2, delta = %.2f +- %.2f cm\n", k, dk, delta, dd)
    for i := range l {
        fit := k / ((l[i] + delta) * (l[i] + delta))
        fmt.Fprintf(&b, "L = %5.1f cm: f = %7.1f Hz, line %7.1f Hz (%+.1f percent)\n", l[i], f[i], fit,
            100*(f[i]/fit-1))
    }
    if os.Getenv("RULER_T") != "" {
        th := nums("RULER_T")[0] * 1e-3
        const e, rho, b1 = 193e9, 7930.0, 1.8751040687
        kt := b1 * b1 / (2 * math.Pi) * th * math.Sqrt(e/(12*rho)) * 1e4
        fmt.Fprintf(&b, "formula for steel %.2f mm thick: K = %.0f Hz cm^2\n", 1000*th, kt)
    }
    t.Log("\n" + b.String())
}
```

## What the lab shows

The beam of @sec:bvp-beam predicts the shape of the law, $1/L^2$, and the shooting program predicts its constant. A real clamp adds a length $\delta$ that no formula gives, and a fit to readings at several lengths finds it, in a few millimetres here. The second tone is a further test: at 12 cm it should lie 6.27 times above the first, near 320 Hz. "Audio Spectrum" in phyphox shows it as a second, weaker peak, if the pluck excites it.
