---
title: "Lab: a phone in free fall"
---

The tests of this chapter check the code against the exact fall. This lab checks the exact fall against a real one, with a phone as the timer. The accelerometer of a phone reads the push that its case gives it, not its motion. A phone at rest on a table reads 9.81 m/s², the push of the table against gravity. A phone in free fall reads close to zero, since nothing pushes it. The time for which it reads near zero is the time of the fall, to compare with $T = \sqrt{2h/g}$ (@fig:gop-drop-setup).

::: figure fig:gop-drop-setup {fig=f5-01-drop-setup width=1}
The set-up of the lab. A thick cushion lies on a bed. A strip of tape on the wall beside it marks the height $h = 0.80$ m above the top of the cushion, measured with a tape measure. The phone is held flat with its bottom edge at the mark, and falls straight down onto the middle of the cushion.
:::

::: lab lab:gop-phone-drop (A phone in free fall) {kind=home kit=phone}
*Goal.* Time the fall of a phone from 0.80 m with its own accelerometer. Find the interval of free fall with the function `Interval` and a test of it. Compare the mean of five drops with $\sqrt{2h/g}$.

*Kit.* A phone with phyphox [@staacks2018], which records the accelerometer and exports the readings as CSV. A thick cushion on a bed or a sofa. A tape measure, a strip of tape and a computer with Go.

*Steps.*

1. Put the cushion on the middle of the bed. Stick the tape on the wall beside it, 0.80 m above the top of the cushion. Read the height to the nearest few millimetres.
2. Open the experiment "Acceleration with g" in phyphox. Its graph of the magnitude of the acceleration should read about 9.8 m/s² with the phone at rest. The information on the sensor gives its rate; many phones give 100 to 500 readings per second.
3. Hold the phone flat over the cushion, with its bottom edge at the mark. Start the recording, wait one second and open your hand. Do not push or turn the phone as you let go.
4. Stop the recording when the phone rests on the cushion, and export the readings as CSV. Repeat for five drops.
5. Read each file into two slices, the times and the magnitudes, as in @exr:gop-read-csv. Call `Interval` with the threshold 3 m/s², and print the end minus the start.
6. Find the mean of the five intervals, their standard deviation and the uncertainty of the mean. Compare the mean with $\sqrt{2h/g}$ and its uncertainty from that of $h$.

::: safety
Drop the phone only onto a thick cushion on a bed or a sofa, from at most 1 m. Never drop it over a hard floor. Keep the phone in its case. Make sure that the cushion lies under the phone before each drop.
:::
:::

## Finding the fall in the readings

The readings at rest scatter around 9.81 m/s², and those in flight scatter around zero. A knock against the phone at rest can bring a reading or two below the threshold. The function `Interval` keeps only the longest run of readings below it:

```go file=examples/F5/freefall/freefall.go region=interval
// Interval returns the start and the end of the longest run of readings
// whose magnitude a is below thr. The run starts at its first reading and
// ends at the first reading after it, so end - start counts whole samples.
// A run still going at the last reading is not counted.
func Interval(t, a []float64, thr float64) (start, end float64) {
    best, first := -1.0, -1
    for i := range a {
        if a[i] < thr {
            if first < 0 {
                first = i
            }
            continue
        }
        if first >= 0 && t[i]-t[first] > best {
            best, start, end = t[i]-t[first], t[first], t[i]
        }
        first = -1
    }
    return start, end
}
```

Its test in `freefall_test.go` builds readings at 400 Hz. There are 200 samples at rest with a knock of two samples, then 162 samples of flight, then the cushion. It asks for the interval from 0.500 to 0.905 s, which skips the knock. A second test asks for an empty interval when no reading falls below the threshold. Write the test before you trust the function with real readings.

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were computed for five drops from a mark 0.800 m above the cushion, sampled at 400 Hz. The hand holds the phone at the mark with a scatter of 4 mm from drop to drop. At rest the magnitude scatters by 0.04 m/s² around 9.81 m/s², and in flight it reads 0.08 m/s² on average. The flight lasts $\sqrt{2h/g}$ for the height of each drop, with no air. On the cushion the reading rises to 45 m/s² and falls back within 0.05 s. @fig:gop-drop-readings shows the first drop.

::: figure fig:gop-drop-readings {fig=f5-01-drop-readings width=1}
The simulated readings of the lab. (a) The magnitude of the acceleration in the first drop against time, at 400 Hz. It reads 9.81 m/s² in the hand and close to zero in flight, from 0.5875 to 0.9950 s (shaded). It then peaks at about 45 m/s² on the cushion and rings down. The dashed line is the threshold of 3 m/s². (b) The intervals of the five drops (dots), at 0.4025, 0.4050 and 0.4075 s. The line is $\sqrt{2h/g} = 0.403924$ s for $h = 0.800$ m, with a band of $\pm 0.76$ ms from the uncertainty of the mark.
:::

The five intervals, in seconds:

| Drop | Start | End | Samples | Interval |
| --- | --- | --- | --- | --- |
| 1 | 0.5875 | 0.9950 | 163 | 0.4075 |
| 2 | 0.5025 | 0.9050 | 161 | 0.4025 |
| 3 | 0.4925 | 0.8975 | 162 | 0.4050 |
| 4 | 0.5825 | 0.9875 | 162 | 0.4050 |
| 5 | 0.4975 | 0.9025 | 162 | 0.4050 |

Each interval is a whole number of samples of 2.5 ms. The mean is $\bar{t} = \qty{0.405000}{s}$, with the standard deviation $s = \qty{1.77}{ms}$. The uncertainty of the mean is $s/\sqrt{5} = \qty{0.79}{ms}$.

The exact fall from $h = \qty{0.800}{m}$ takes $T = \sqrt{2 \times 0.800/9.80665} = \qty{0.403924}{s}$. The tape reads the mark with a standard uncertainty of 3 mm. Since $T \propto h^{1/2}$, that gives $u(T) = T\,u(h)/(2h) = \qty{0.76}{ms}$. The mean lies $\qty{1.08}{ms}$ after $T$. The two uncertainties are independent, so the difference has the uncertainty $\sqrt{0.79^2 + 0.76^2} = \qty{1.09}{ms}$. The difference is 0.98 times its uncertainty, so the readings agree with the exact fall.

## What the readings say

The scatter of 1.77 ms has two parts. The hand holds the phone 4 mm higher or lower each time, which moves $T$ by about 1.0 ms. The sampling adds the rest. The start of a run is the first sample after the release, late by up to one sample. The end is late by up to one sample after the reading crosses the threshold. The difference of two such delays scatters by the period divided by $\sqrt{6}$, which is 1.02 ms for the period of 2.5 ms. On average the two delays cancel.

One delay does not cancel. On the cushion the reading rises from zero, and it crosses 3 m/s² only after a while. For the cushion of the simulation, a rise to 45 m/s² as half a sine over 0.05 s, that delay is $(0.05/\pi)\arcsin(3/45) = \qty{1.06}{ms}$. It accounts for nearly the whole difference of 1.08 ms. A softer cushion would make it longer, and a lower threshold shorter. The threshold must still stay well above the scatter of the readings in flight.

The simulation leaves out two effects that a real drop has. A phone that falls flat feels the drag of the air, and @exr:gop-drop-air finds that it lands about 2 ms late. A phone that turns as it falls reads the push toward the axis of its turn. That push is $\omega^2 r$ for a sensor at the distance $r$ from the axis. A real result several milliseconds after $T$ points to one of these. It does not point to a fault in `Interval`, which its test has already checked.

::: check chk:gop-lab
1. A phone samples at 100 Hz. By how much can the sampling make a single interval differ from the time of the fall?
2. Why does `Interval` keep the longest run below the threshold and not the first?
3. The mark is read with $u(h) = \qty{1}{mm}$. Find $u(T)$ for $h = 0.800$ m.
:::
