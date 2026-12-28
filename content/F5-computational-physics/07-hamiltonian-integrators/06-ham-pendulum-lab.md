---
title: "Lab: a large swing"
---

A pendulum that swings through a small angle has the period $2\pi\sqrt{L/g}$, whatever the angle. A pendulum swung from 90 degrees does not. Its period is longer, by 18 percent, and it shrinks as the swing dies down. No formula from school gives it, but the leapfrog does, for any angle. This lab swings a phone on a string from 90 degrees. The gyroscope of the phone records the swing, and the record is compared with the leapfrog.

::: lab lab:ham-large-swing (A large swing) {kind=home kit=phone}
*Goal.* Record the swing of a phone hung on a string and let go from 90 degrees. Find the period and the amplitude of each swing from the rate of turn. Compare each period with the leapfrog at that amplitude, and with $2\pi\sqrt{L/g}$.

*Kit.* A phone with the free app phyphox, in a case. A strong string about 1 m long and tape, or a small bag to hold the phone. A hook or a door frame to hang it from. A tape measure. A cushion. A computer to read the file that phyphox exports.

*Steps.*

1. Put the phone in the bag, or tape it firmly to the string. Tie the string to the hook so that the centre of the phone hangs about 75 cm below it. Measure the length $L$ from the hook to the centre of the phone.
2. In phyphox, open "Gyroscope (rotation rate)". Set the rate to 100 readings per second if the app allows it. Find which axis of the phone points along the axis of the swing, at right angles to its plane.
3. Lift the phone to the side, with the string straight and level. Start the recording, and hold the phone still for one second.
4. Let go without a push. Let the phone swing for a minute without touching it, and stop the recording.
5. Export the record as a CSV file, and keep the time and the axis of the swing. Repeat the run twice.
6. In the folder `examples` of the handbook, put the path of your file in `Example_swing`, set `L` to your length, and run `go test ./F5/verlet -run Example_swing -v`.

::: safety
Clear the space under the swing, and put the cushion below the lowest point. Keep people and objects out of the arc. At the bottom of a swing from 90 degrees, the string pulls with three times the weight of the phone. Use a string and a hook that hold far more. Check the knot before each run.
:::
:::

## The record

*Simulated readings.* The numbers in this section are simulated readings, not a measurement. They come from the data set `phone-pendulum`, computed from a model of the swing with the errors of a gyroscope added. Make your own run and use your own numbers.

The model hangs the phone 0.75 m below the hook, with $g = 9.81$ m/s². The air slows the swing by a damping term $-\gamma\dot\theta$ with $\gamma = 0.004$ s⁻¹. The phone is let go from 90 degrees at $t = 1$ s. The gyroscope reads the rate $\dot\theta$ every 0.01 s for 61 s. Each reading has a bias of 0.003 rad/s and a random error of 0.010 rad/s.

@fig:ham-lab (a) shows the start of the record. Before 1 s the readings scatter about the bias. Then the rate swings back and forth, up to 5.1 rad/s either way as the phone passes the bottom. The test `Example_swing` reads the record and does the analysis in four steps:

- The mean of the readings before 0.95 s is the bias, 0.0022 rad/s, and their spread is the noise, 0.0097 rad/s. The bias is subtracted from every reading.
- At each turning point the rate crosses 0. A straight line between the two readings on either side places the crossing. The record holds 59 turning points.
- Between two turning points, the phone sweeps from one side to the other. The trapezoid rule of Chapter 5 adds up the rate to give the angle swept. Half of it is the amplitude of that swing.
- The time from one turning point to the next but one is a period. Its amplitude is the mean of the two swings in it.

For each period, the test then runs the leapfrog of @sec:ham-leapfrog from that amplitude at rest. It finds the first time the angle reaches 0, a quarter of the period:

```go file=examples/F5/verlet/swing_test.go region=period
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
```

The pendulum here has $\omega_0 = 1$. The period in seconds is the result divided by $\omega_0 = \sqrt{g/L} = 3.617$ s⁻¹. The step $h = 0.001$ is short: by @sec:ham-leapfrog, the leapfrog then runs fast by about $h^2/24 = 4 \times 10^{-8}$ of the period. The second function gives the exact period of the pendulum by the arithmetic-geometric mean of Gauss, a check that the leapfrog does not need.

## Period against amplitude

| period | starts (s) | amplitude (degrees) | measured (s) | leapfrog (s) |
| --- | --- | --- | --- | --- |
| 1 | 2.025 | 89.55 | 2.0481 | 2.0470 |
| 6 | 12.227 | 87.50 | 2.0305 | 2.0306 |
| 11 | 22.349 | 85.48 | 2.0135 | 2.0152 |
| 16 | 32.394 | 83.54 | 2.0020 | 2.0009 |
| 21 | 42.373 | 81.69 | 1.9878 | 1.9878 |
| 26 | 52.286 | 79.85 | 1.9760 | 1.9751 |

: Every fifth period of the simulated record of `phone-pendulum`, from `Example_swing`. The leapfrog period is computed at the measured amplitude; the exact period from the arithmetic-geometric mean agrees with it to all the digits shown. {#tbl:ham-swing}

The swing dies down from 89.55 to 79.85 degrees in 50 s. Over the same time the period falls from 2.048 to 1.976 s. The small-swing period is $2\pi\sqrt{L/g} = 1.7373$ s. At 89.55 degrees the measured period is 1.18 times as long. So the formula for small swings is wrong by 18 percent here, and by 14 percent even at 80 degrees.

The leapfrog follows the measured periods. Over all 29 periods, the measured period minus the leapfrog period has the mean 0.04 ms and the standard deviation 0.82 ms. Is that spread the noise of the readings? Near a turning point the rate changes by about 0.13 rad/s between readings. A reading error of 0.0097 rad/s then moves the crossing by about 0.6 ms. A period is the difference of two crossings, so its error is about $\sqrt2 \times 0.6 = 0.85$ ms, close to the 0.82 ms found. The mean has the standard error $0.82/\sqrt{29} = 0.15$ ms, and 0.04 ms lies well within it. Within the noise, the measured periods and the leapfrog agree at every amplitude.

::: figure fig:ham-lab {fig=f5-07-lab width=1}
Simulated readings of a phone swung on a string from 90 degrees, from the data set phone-pendulum. (a) The rate of turn from the gyroscope for the first 8 s, after the bias is subtracted. The phone is let go at 1 s. (b) The period of each swing against its amplitude. The dots are the measured periods, the black curve is the leapfrog at each amplitude, and the dashed line is the small-swing period $2\pi\sqrt{L/g} = 1.737$ s.
:::

Your own run will differ in three ways. First, a phone is not a point. Its size makes the pendulum a little longer in effect, by $I/(mL)$, where $I$ is its moment of inertia about its centre. A phone 15 cm long adds about 2.5 mm to 75 cm, and the period grows by 0.17 percent. Second, the string stretches under the pull at the bottom of each swing. Third, the bag and the phone feel more drag than the model, so the swing dies down faster. Each period should still match the leapfrog at its own amplitude. That is why the analysis takes the amplitude from each swing.
