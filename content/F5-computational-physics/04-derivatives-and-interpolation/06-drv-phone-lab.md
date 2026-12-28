---
title: "Lab: velocity from a phone"
---

A phone carries an accelerometer, and the free app phyphox reads it many times a second. Lay the phone on a table and give it a short push. It slides, slows down by friction and stops. The record of its acceleration shows the push, the slide and the stop. This lab takes derivatives of that record and tests @sec:drv-noisy-data on it. It also finds the speed of the phone at the start of its free slide, and checks it with a ruler.

::: lab lab:drv-phone-push (A phone pushed across a table) {kind=home kit=phone}
*Goal.* Record the acceleration of a phone that is pushed across a table and slides to a stop. Measure the noise of the accelerometer and the noise of its derivative, the *jerk*, at three steps. Find the speed of the phone at the start of its free slide from the deceleration and the time of the slide. Compare the slide with the distance on a ruler.

*Kit.* A phone with the free app phyphox. A smooth, level table at least 1 m long. Masking tape, a pencil, and a ruler or a tape measure. A computer to read the file that phyphox exports.

*Steps.*

1. Stick a strip of tape along the table, and mark a start line across it. Lay the phone flat on the table, screen up, with its long side along the tape and its back edge on the start line.
2. In phyphox, open "Acceleration (without g)". Set the rate to 100 readings per second if the app allows it. Note which axis runs along the long side of the phone.
3. Start the recording, and keep your hands off the phone for one second.
4. Push the phone along the tape with one finger, in a short, firm stroke, and take the finger away. Let it slide to a stop. Do not touch it, and wait two seconds more before you stop the recording.
5. Mark the back edge of the phone at its stop, and measure the distance from the start line to that mark.
6. Export the record as a CSV file, and keep the column of the long axis. Repeat the run three times.

::: safety
Push the phone along the middle of the table, never towards its edge. Put a book or a cushion at the far end in case it slides too far. Use a table without loose objects or drinks on it. If the phone has a glass back, a case protects it from scratches.
:::
:::

## The record

*Simulated readings.* The numbers in this section are simulated readings, not a measurement. They were computed from a model of the push, with random errors, by the program of the data set `phone-push`. Make your own run and use your own numbers.

The model pushed the phone for 0.15 s with an acceleration that rose to 20 m/s² and fell back to 0. Kinetic friction slowed it at $\mu g$ with $\mu = 0.25$. The accelerometer read every 0.01 s for 4 s. Each reading had an offset of 0.018 m/s² and a random error of 0.030 m/s². The simulated ruler gave the distance $0.363 \pm 0.002$ m from the start line to the stop.

@fig:drv-lab (a) shows the middle of the record. Up to 1.02 s the readings scatter about a small offset. During the push they rise to 17.5 m/s² near 1.08 s and fall again. From 1.16 s they stay near $-2.45$ m/s², the deceleration of the slide. Between 1.62 s and 1.63 s they jump back to the offset: the phone has stopped. The test below reads the record and does the analysis of this section:

```go file=examples/F5/diff/phone_test.go region=phoneexample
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
```

The readings while the phone is at rest give the offset 0.0163 m/s² and the noise $\sigma = 0.0314$ m/s². The offset is subtracted from every reading.

## The jerk at three steps

The test takes the jerk by central differences with the steps $h = 0.01$, 0.04 and 0.16 s. While the phone is at rest the true jerk is 0, so these differences show only the noise. Their standard deviations are 2.14, 0.548 and 0.140 m/s³. @eq:drv-noise predicts $\sigma/(\sqrt2\,h)$: 2.22, 0.556 and 0.139 m/s³. Each measured value agrees with its prediction within 4 percent. Four times the step gives a quarter of the noise.

During the push the step matters the other way. With $h = 0.01$ s the largest jerk is 410 m/s³. With $h = 0.04$ s it is 218 m/s³, and with $h = 0.16$ s only 55 m/s³. The model's push has the largest jerk $\pi P/\tau = 419$ m/s³, where $P = 20$ m/s² and $\tau = 0.15$ s. So the smallest step comes closest. The push lasts 0.15 s, and a central difference with $h = 0.16$ s spans 0.32 s, more than twice the push. Its truncation error is no longer small; it smears the push out. Here the signal is large and the noise is small, so the smallest step wins.

At the stop the acceleration jumps from $-2.45$ m/s² to 0 between two readings. A jump has no derivative. The difference across it is the jump divided by $2h$, about $2.45/(2h)$. The test finds 124.9, 31.5 and 7.9 m/s³. These grow as the step shrinks, close to $2.45/(2h) = 122.5$, 30.6 and 7.7 m/s³. A smaller step makes the peak taller and narrower, and it never converges. What the jerk does give is the time of the stop: the peak with $h = 0.01$ s marks the jump between 1.62 s and 1.63 s.

::: figure fig:drv-lab {fig=f5-04-lab width=1}
Simulated readings of a phone pushed across a table, from the data set phone-push. (a) The acceleration along the long axis, every 0.01 s, after the offset is subtracted. The push, the slide at about $-2.45$ m/s², and the stop between 1.62 s and 1.63 s are marked. (b) The jerk from central differences with the steps $h = 0.01$ s (hollow dots), 0.04 s (black curve) and 0.16 s (accent curve).
:::

## The speed at the start of the slide

From 1.16 s to the stop, the only force along the table is friction, and the deceleration is constant. Its mean over the 47 readings of the slide is $a_\mathrm{f} = 2.451$ m/s². The standard deviation of the mean is $\sigma/\sqrt{47} = 0.005$ m/s². Take the stop at $t_\mathrm{s} = 1.625$ s, halfway between the readings on both sides of the jump. The slide starts at the first reading on the plateau, $t_\mathrm{p} = 1.16$ s.

With a constant deceleration, the speed falls on a straight line to 0 at $t_\mathrm{s}$. So the speed at $t_\mathrm{p}$ is

$$ v_\mathrm{p} = a_\mathrm{f}(t_\mathrm{s} - t_\mathrm{p}) = 2.451 \times 0.465 = 1.140\ \mathrm{m/s}. $$

Each of the two times lies somewhere within half a sampling interval, $\pm 0.005$ s, of its value. A rectangular distribution of that half width has the standard uncertainty $0.005/\sqrt3 = 0.0029$ s. The two times are independent, so $u(t_\mathrm{s} - t_\mathrm{p}) = 0.0041$ s, 0.88 percent of 0.465 s. The deceleration adds 0.19 percent. Together they give $v_\mathrm{p} = 1.140 \pm 0.010$ m/s. The speed in the model was 1.143 m/s at 1.16 s, within the uncertainty.

The phone covered the distance $v_\mathrm{p}(t_\mathrm{s} - t_\mathrm{p})/2 = 0.265$ m in the slide. The relative uncertainty of that distance is $\sqrt{(2 \times 0.0088)^2 + 0.0019^2} = 1.8$ percent, so it is $0.265 \pm 0.005$ m. The ruler gave $0.363 \pm 0.002$ m from the start line. The difference, $0.098 \pm 0.005$ m, is the distance covered before 1.16 s. Is it plausible? The phone left its place near 1.02 s and reached 1.14 m/s by 1.16 s. Over those 0.14 s its mean speed lay between 0 and 1.14 m/s. So the phone covered between 0 and 0.16 m during the push, and 0.098 m is inside that range. A sharper check needs the whole record of the speed during the push, and that takes an integral, the subject of the next chapter.

Your own record will differ. A real accelerometer filters its readings, so the jump at the stop is spread over a few readings. The offset may drift, and the table may not be level. A tilt of 1° adds $g \sin 1° = 0.17$ m/s² to every reading along the slope, so measure the offset before and after the run.
