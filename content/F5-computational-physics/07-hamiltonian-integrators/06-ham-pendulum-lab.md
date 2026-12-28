---
title: "Lab: a large swing"
---

A pendulum that swings through a small angle has the period $2\pi\sqrt{L/g}$, whatever the angle. A pendulum swung from 90 degrees does not. Its period is longer, by 18 percent, and it shrinks as the swing dies down. No formula from school gives it, but the leapfrog does, for any angle. This lab hangs a phone on two strings and swings it from 90 degrees. The gyroscope of the phone records the swing, and the record is compared with the leapfrog.

::: lab lab:ham-large-swing (A large swing) {kind=home kit=phone}
*Goal.* Record the swing of a phone hung on two strings and let go from 90 degrees. Find the period and the amplitude of each swing from the rate of turn. Compare each period with the leapfrog at that amplitude, and with $2\pi\sqrt{L/g}$.

*Kit.* A phone with the free app phyphox, in a case. Two strong strings, each about 1 m long, and strong tape. Two hooks at the same height, 40 to 80 cm apart, for example on the two sides of a door frame. A tape measure. A cushion. A computer to read the file that phyphox exports.

*Steps.*

1. Tape one end of each string firmly to a top corner of the phone case. Tie the other ends to the two hooks, so that the strings form a V. On a single string the phone would twist, and the gyroscope would no longer read the angle of the swing. The V holds it, and the phone swings at right angles to the line joining the hooks. Adjust the strings so that the centre of the phone hangs about 75 cm below that line. The length $L$ is this vertical distance from the line of the hooks to the centre of the phone: measure it.
2. In phyphox, open "Gyroscope (rotation rate)". Set the rate to 100 readings per second if the app allows it. Find which axis of the phone points along the line of the hooks, at right angles to the plane of the swing. For a phone that hangs upright, it is the axis x.
3. Lift the phone out to the side until both strings are straight and horizontal, with the phone at the height of the hooks. Start the recording, and hold the phone still for one second.
4. Let go without a push. Let the phone swing for a minute without touching it, and stop the recording.
5. Export the record in the format "CSV (Comma, decimal point)". Repeat the run twice.
6. Open a terminal in the folder `examples` of the handbook. Run `SWING_FILE=run1.csv SWING_L=0.75 SWING_COL=1 go test ./F5/verlet -run TestMySwing -v`, with the path of your file and your length in metres. `SWING_COL` is the column of the swing axis, counted from 0, with the time in column 0. In a phyphox export the axis x is column 1. On Windows, give the three values with `set` first. The test finds the release by itself and prints a table like @tbl:ham-swing for your run.

::: safety
Clear the space under the swing, and put the cushion below the lowest point. At 90 degrees the phone is 0.75 m out from the line of the hooks, so keep about 0.75 m free on each side. Keep people and objects out of the arc. At the bottom of a swing from 90 degrees, the two strings together pull with three times the weight of the phone. Use strings, tape and hooks that hold far more. Check the tape and the knots before each run.
:::
:::

## The record

*Simulated readings.* The numbers in this section are simulated readings, not a measurement. They come from the data set `phone-pendulum`, computed from a model of the swing with the errors of a gyroscope added. Make your own run and use your own numbers.

The model hangs the phone 0.75 m below the line of the hooks, with $g = 9.81$ m/s². The air slows the swing by a damping term $-\gamma\dot\theta$ with $\gamma = 0.004$ s⁻¹. The phone is let go from 90 degrees at $t = 1$ s. The gyroscope reads the rate $\dot\theta$ every 0.01 s for 61 s. Each reading has a bias of 0.003 rad/s and a random error of 0.010 rad/s.

@fig:ham-lab (a) shows the start of the record. Before 1 s the readings scatter about the bias. Then the rate swings back and forth, up to 5.1 rad/s either way as the phone passes the bottom. The function `Swing` of the test file reads the record and does the analysis in four steps. `Example_swing` runs it on this record, and `TestMySwing` on yours.

- The first reading above 0.5 rad/s marks the release, here at 1.04 s. The readings that end 0.1 s before it scatter about the bias. Their mean is the bias, 0.0022 rad/s, and their spread is the noise, 0.0097 rad/s. The bias is subtracted from every reading.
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

The leapfrog follows the measured periods. Over all 29 periods, the measured period minus the leapfrog period has the mean 0.04 ms and the standard deviation 0.82 ms. Is that spread the noise of the readings? Near a turning point the rate changes by about 0.13 rad/s between readings. A reading error of 0.0097 rad/s then moves the crossing by about 0.6 ms. A period is the difference of two crossings, so its error is about $\sqrt2 \times 0.6 = 0.85$ ms, close to the 0.82 ms found. The 29 periods follow one another, so each turning point inside the record ends one period and starts the next. Its error cancels in the sum of the periods, which is the last crossing minus the first. So the mean of the measured periods has the error $0.85/29 = 0.03$ ms. The rule $s/\sqrt{N}$ for independent errors would give 0.15 ms, five times too much. The leapfrog periods add about as much noise again, through the measured amplitudes. Run again 200 times with fresh noise, the model gives the mean difference a spread of 0.04 ms. So 0.04 ms is about one standard error. Within the noise, the measured periods and the leapfrog agree at every amplitude.

::: figure fig:ham-lab {fig=f5-07-lab width=1}
Simulated readings of a phone swung on two strings from 90 degrees, from the data set phone-pendulum. (a) The rate of turn from the gyroscope for the first 8 s, after the bias is subtracted. The phone is let go at 1 s. (b) The period of each swing against its amplitude. The dots are the measured periods, the black curve is the leapfrog at each amplitude, and the dashed line is the small-swing period $2\pi\sqrt{L/g} = 1.737$ s.
:::

Your own run will differ in three ways. First, a phone is not a point. Its size makes the pendulum a little longer in effect, by $I/(mL)$, where $I$ is its moment of inertia about its centre. A phone 15 cm long adds about 2.5 mm to 75 cm, and the period grows by 0.17 percent. Second, the strings stretch under the pull at the bottom of each swing. Third, the phone and the strings feel more drag than the model, so the swing dies down faster. Each period should still match the leapfrog at its own amplitude. That is why the analysis takes the amplitude from each swing.
