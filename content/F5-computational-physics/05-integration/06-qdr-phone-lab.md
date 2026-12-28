---
title: "Lab: how far did the phone move?"
---

In the lab of @sec:drv-phone-lab, a finger pushed a phone across a table, and its accelerometer recorded the push, the slide and the stop. That lab found the speed at the start of the slide from the friction. It could not say how far the phone moved during the push. This lab integrates the whole record twice. It answers the question of the chapter: how far did the phone move, by its own accelerometer and nothing else?

::: lab lab:qdr-phone-push (The distance of a pushed phone) {kind=home kit=phone}
*Goal.* Find the distance that a phone moves during and after a push from its own record of acceleration, with an uncertainty. Compare it with the distance on a ruler.

*Kit.* A phone with the free app phyphox. A smooth, level table at least 1 m long. Masking tape, a pencil, and a ruler or a tape measure. A computer to read the file that phyphox exports.

*Steps.*

1. Record a push as in the lab of @sec:drv-phone-lab, or use your record from it. Keep the phone at rest for at least two seconds before the push and after the stop. Measure the distance from the start line to the stop with the ruler.
2. Find the readings at rest before the push and after the stop. Their mean is the offset, and their standard deviation is the noise. Divide the noise by the square root of their number to get the uncertainty of the offset.
3. Subtract the offset from every reading.
4. Take the last reading at rest before the push and the first reading at rest after the stop. Between them, integrate the readings once with @eq:qdr-running to get the velocity, and once more to get the position.
5. Check that the velocity at the end is 0 within its uncertainty. Compare the position at the end with the ruler.
6. Repeat with the offset left in, and over the whole record, to see what each choice costs.

::: safety
Push the phone along the middle of the table, never towards its edge. Put a book or a cushion at the far end in case it slides too far. Use a table without loose objects or drinks on it. If the phone has a glass back, a case protects it from scratches.
:::
:::

## The record

*Simulated readings.* The numbers in this section are simulated readings, not a measurement. They come from the data set `phone-push`, the same simulated record as in @sec:drv-phone-lab. Make your own run and use your own numbers.

The phone is at rest before 0.95 s and after 1.70 s. The test below takes the 325 readings outside that window as the readings at rest. It integrates the record twice in three ways:

```go file=examples/F5/quad/quad_test.go region=phoneexample
func Example_phonePush() {
    a, err := readPush("../../../data/F5/phone-push/extract/push.csv")
    if err != nil {
        fmt.Println(err)
        return
    }
    const dt = 0.01
    // the phone is at rest before 0.95 s and after 1.70 s
    var rest []float64
    for i, v := range a {
        if i < 95 || i >= 170 {
            rest = append(rest, v)
        }
    }
    n := float64(len(rest))
    off := 0.0
    for _, v := range rest {
        off += v
    }
    off /= n
    ss := 0.0
    for _, v := range rest {
        ss += (v - off) * (v - off)
    }
    sigma := math.Sqrt(ss / (n - 1))
    fmt.Printf("%d quiet readings: offset %.5f m/s², noise %.4f m/s², u(offset) %.5f m/s²\n",
        len(rest), off, sigma, sigma/math.Sqrt(n))
    // twice over the whole record, without and with the offset
    raw := Running(Running(a, dt), dt)
    b := make([]float64, len(a))
    for i := range a {
        b[i] = a[i] - off
    }
    v := Running(b, dt)
    x := Running(v, dt)
    fmt.Printf("whole record, raw:       x(1.70 s) = %.4f m, x(3.99 s) = %.4f m\n", raw[170], raw[399])
    fmt.Printf("whole record, corrected: x(1.70 s) = %.4f m, x(3.99 s) = %.4f m\n", x[170], x[399])
    // only the window of the motion, from rest to rest
    vw := Running(b[95:171], dt)
    xw := Running(vw, dt)
    T := 0.75
    ux := math.Hypot(sigma/math.Sqrt(n)*T*T/2, sigma*math.Sqrt(dt*T*T*T/3))
    fmt.Printf("window 0.95 s to 1.70 s: v = %.4f m/s at the end, x = %.4f m, u(x) = %.4f m\n",
        vw[len(vw)-1], xw[len(xw)-1], ux)
    // Output:
    // 325 quiet readings: offset 0.01626 m/s², noise 0.0314 m/s², u(offset) 0.00174 m/s²
    // whole record, raw:       x(1.70 s) = 0.3822 m, x(3.99 s) = 0.4860 m
    // whole record, corrected: x(1.70 s) = 0.3587 m, x(3.99 s) = 0.3565 m
    // window 0.95 s to 1.70 s: v = 0.0022 m/s at the end, x = 0.3627 m, u(x) = 0.0013 m
}
```

The readings at rest give the offset $\hat b = 0.01626$ m/s², the noise $\sigma = 0.0314$ m/s², and $u(\hat b) = 0.0314/\sqrt{325} = 0.00174$ m/s².

## Three integrals

@fig:qdr-lab shows the three results. Left in, the offset adds $\hat b t^2/2$ to the position. Over the whole record, from 0 to 3.99 s, the raw position reaches 0.486 m, a third more than the ruler. At 1.70 s, when the phone has stopped, it reads 0.382 m. That is 0.0235 m more than the corrected integral below, and the offset accounts for all of it: $0.01626 \times 1.70^2/2 = 0.0235$ m.

With the offset subtracted, the position at 1.70 s is 0.3587 m. After the stop it drifts back by 2 mm, to 0.3565 m at 3.99 s. Two errors were integrated that need not be. Before 0.95 s, the phone is known to be at rest, yet the noise of those readings enters the velocity. After 1.70 s the same holds, and the residual offset adds its drift too.

The third integral uses only the window from 0.95 s to 1.70 s, from rest to rest. It gives

$$ x = 0.3627\ \mathrm{m}. $$

::: figure fig:qdr-lab {fig=f5-05-lab width=1}
Simulated readings of a phone pushed across a table, from the data set phone-push, integrated twice by the trapezoid rule. (a) The acceleration after the offset of 0.0163 m/s² is subtracted. (b) The velocity over the whole record, with the offset left in (grey) and subtracted (black). (c) The position, the same way, and from the window between 0.95 s and 1.70 s only (in colour). The bar at the right marks the ruler, $0.363 \pm 0.002$ m.
:::

## The uncertainty

The window lasts $T = 0.75$ s. Two errors reach the position, and they are independent. The offset is measured from readings outside the window, and the noise comes from readings inside it.

- The residual offset gives $u(\hat b)\,T^2/2 = 0.00174 \times 0.75^2/2 = 0.00049$ m, by @eq:qdr-offset-drift.
- The noise gives $\sigma\sqrt{\Delta t\,T^3/3} = 0.0314 \times \sqrt{0.01 \times 0.75^3/3} = 0.00118$ m, by @eq:qdr-noise-x.

Added in quadrature, they give $u(x) = 0.0013$ m. The rule's own error is smaller still. The worst place is the stop, where the acceleration jumps by 2.45 m/s² inside one step. That costs at most half the jump times $\Delta t$ in the velocity, 0.012 m/s, for the 0.075 s that remain in the window. In the position that is at most 0.0009 m, and much less when the jump falls near the middle of the step.

So the accelerometer says $x = 0.3627 \pm 0.0013$ m, and the ruler $0.363 \pm 0.002$ m. They differ by 0.0003 m, against a combined standard uncertainty of 0.0024 m. They agree.

## Checks inside the record

The velocity at the end of the window should be 0. It is 0.0022 m/s. The noise gives $\sigma\sqrt{\Delta t\,T} = 0.0027$ m/s by @eq:qdr-noise-v, and the residual offset $u(\hat b)\,T = 0.0013$ m/s. Together that is 0.0030 m/s, so 0.0022 m/s is within one standard uncertainty.

The lab of @sec:drv-phone-lab found the speed $1.140 \pm 0.010$ m/s at 1.16 s, from the friction. The integral gives 1.138 m/s there, inside that range. It also found that the phone covered $0.098 \pm 0.005$ m before 1.16 s, as the difference between the ruler and the slide. The integral gives 0.095 m up to 1.16 s, within that uncertainty. The two labs used the same record in different ways, and they agree.

Your own record will differ. A tilt of 1° adds $g\sin 1° = 0.17$ m/s² along the slope, ten times the offset here. Measure the offset with the phone at rest in its place on the table. A sensor that filters its readings spreads the stop over several readings, which harms the integral less than the derivative. If the end velocity is far from 0, look first for a change of the offset during the run.
