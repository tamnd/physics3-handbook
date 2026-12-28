---
title: Derivatives of measured data
---

In @sec:drv-best-step the error of each value was round-off, near $10^{-16}$ of the value. A measured value has a much larger error. A sprint time is uncertain by 0.02 s, and a cheap distance sensor by a millimetre. The balance of @sec:drv-best-step still holds, but it moves to much larger steps.

## Noise in a difference

Let a sensor read the values $y_j = f(t_j) + e_j$ at the times $t_j = j\,\Delta t$, where $\Delta t$ is the sampling interval. Let the errors $e_j$ be independent, with mean 0 and standard deviation $\sigma$. A difference need not use neighbouring readings. With the step $h = k\,\Delta t$, the central difference is $(y_{j+k} - y_{j-k})/(2h)$. Its error has two parts. One is the truncation error of @eq:drv-central-error. The other is $(e_{j+k} - e_{j-k})/(2h)$, the noise. The difference of two independent errors has the standard deviation $\sqrt2\,\sigma$. The second difference has the weights 1, $-2$ and 1, so its noise has the variance $(1 + 4 + 1)\sigma^2/h^4$. Hence

$$ \sigma_{D_0} = \frac{\sigma}{\sqrt2\,h}, \qquad \sigma_{D^2} = \frac{\sqrt6\,\sigma}{h^2}. $$ {#eq:drv-noise}

These have the same form as the round-off terms of @sec:drv-best-step, with $\sigma$ in place of the round-off error. Halving the step doubles the noise of a slope and multiplies the noise of a second difference by four. The sprint of @sec:drv-differences showed the first rule: the central speed with $h = 10$ m had half the uncertainty of the speed over 10 m.

Add the size of the truncation error to the standard deviation of the noise, as @sec:drv-best-step added the two bounds. The sum $h^2 \lvert f''' \rvert/6 + \sigma/(\sqrt2\,h)$ is smallest at

$$ h_\sigma = \left(\frac{3\sigma}{\sqrt2\,\lvert f''' \rvert}\right)^{1/3}. $$ {#eq:drv-noisy-step}

This is @eq:drv-central-best with $\sigma/\sqrt2$ in place of $\epsilon_\mathrm{m}\lvert f \rvert/2$. The step grows only as the cube root of the noise. Noise a thousand times larger calls for a step ten times larger.

## A simulated spring

Take a mass on a spring with the position $f(t) = A \sin \omega t$, where $A = 0.1$ m and $\omega = 2\pi$ rad/s. A sensor reads it every 0.01 s with independent errors of $\sigma = 1$ mm. The readings are simulated: the test adds normal noise from a fixed seed, so it prints the same numbers every time. The amplitude of the velocity is $A\omega = 0.628$ m/s. The smallest step, $h = 0.01$ s, gives the noise $\sigma/(\sqrt2\,h) = 0.071$ m/s, 11 percent of that amplitude. The third derivative is at most $A\omega^3 = 24.8$ m/s³. So @eq:drv-noisy-step gives $h_\sigma = 0.044$ s, about four sampling intervals.

The test computes the velocity at 300 times, three periods of the motion, and prints the root mean square of the error at each step. The lines of its output that start with `line` belong to the next part.

```go file=examples/F5/diff/noisy_test.go region=noisyexample
func ExampleLineSlope() {
    y, dt := spring(), 0.01
    rms := func(d func(j int) float64) float64 {
        s := 0.0
        for j := 50; j < 350; j++ { // three periods
            e := d(j) - 0.2*math.Pi*math.Cos(2*math.Pi*float64(j)*dt)
            s += e * e
        }
        return math.Sqrt(s / 300)
    }
    for _, k := range []int{1, 2, 4, 8, 16} {
        e := rms(func(j int) float64 { return (y[j+k] - y[j-k]) / (2 * float64(k) * dt) })
        fmt.Printf("central, h = %.2f s: rms error %.4f m/s\n", float64(k)*dt, e)
    }
    for _, m := range []int{2, 4, 6, 8} {
        e := rms(func(j int) float64 { return LineSlope(y, j, m, dt) })
        fmt.Printf("line, %2d points: rms error %.4f m/s\n", 2*m+1, e)
    }
    // Output:
    // central, h = 0.01 s: rms error 0.0653 m/s
    // central, h = 0.02 s: rms error 0.0377 m/s
    // central, h = 0.04 s: rms error 0.0194 m/s
    // central, h = 0.08 s: rms error 0.0201 m/s
    // central, h = 0.16 s: rms error 0.0707 m/s
    // line,  5 points: rms error 0.0338 m/s
    // line,  9 points: rms error 0.0142 m/s
    // line, 13 points: rms error 0.0102 m/s
    // line, 17 points: rms error 0.0127 m/s
}
```

The error falls from 0.065 m/s at $h = 0.01$ s to 0.019 m/s at $h = 0.04$ s, and grows again at longer steps. The hollow dots of @fig:drv-noise (b) show these errors. The noise and the truncation are independent, so their mean squares add. The truncation error has the mean square $(A\omega^3 h^2/6)^2/2$, because $\cos^2$ averages to $1/2$ over a period. With the noise from @eq:drv-noise, this predicts 0.071, 0.035, 0.018, 0.021 and 0.075 m/s for the five steps. The measured values agree within 10 percent. At $h = 0.16$ s the Taylor estimate runs high, because $\omega h = 1$ is not small.

## A line through the window

The central difference with $h = 0.04$ s uses two of the nine readings from $y_{j-4}$ to $y_{j+4}$. It throws away the seven between them. A straight line fitted to all nine by least squares uses them all. Number the $2m + 1$ readings of the window by $k = -m, \dots, m$. Their times $kh$ are symmetric about 0, with $h = \Delta t$ here. So the slope of the line has a short form:

$$ \hat b = \frac{\sum_{k=-m}^{m} k\,y_{j+k}}{h \sum_{k=-m}^{m} k^2}, \qquad \sum_{k=-m}^{m} k^2 = \frac{m(m + 1)(2m + 1)}{3}. $$ {#eq:drv-line-slope}

For $m = 1$ this is the central difference. The function `LineSlope` computes it.

```go file=examples/F5/diff/noisy.go region=lineslope
// LineSlope returns the slope of the least-squares straight line through the
// 2m+1 values y[j-m], ..., y[j+m], taken at the spacing h. The line's slope is
// the sum of k y[j+k] over k = -m, ..., m, divided by h times the sum of k².
// For m = 1 it is the central difference with the step h.
func LineSlope(y []float64, j, m int, h float64) float64 {
    s, q := 0.0, 0.0
    for k := -m; k <= m; k++ {
        s += float64(k) * y[j+k]
        q += float64(k * k)
    }
    return s / (q * h)
}
```

The noise of $\hat b$ follows from its weights $k/(h \sum k^2)$. Its variance is $\sigma^2/(h^2 \sum k^2) = 3\sigma^2/\big(h^2 m(m + 1)(2m + 1)\big)$. Its standard deviation falls as $m^{-3/2}$ for large $m$. The central difference across the same window, with the step $mh$, gains only $1/m$.

The truncation error comes from Taylor's theorem, if $f$ has five continuous derivatives. Write $y_{j+k} = f + f' kh + f'' k^2h^2/2 + f''' k^3h^3/6 + \dots$, with the derivatives at $t_j$. Multiply by $k$ and sum over the window. The sums of odd powers of $k$ vanish, and

$$ \hat b = f'(t_j) + \frac{f'''(t_j)\,h^2}{6} \frac{\sum k^4}{\sum k^2} + O(h^4), \qquad \frac{\sum k^4}{\sum k^2} = \frac{3m^2 + 3m - 1}{5}. $$ {#eq:drv-line-bias}

For nine readings, $m = 4$, the factor $\sum k^4/(6\sum k^2)$ is 1.97. The central difference with the step $4h$ has the factor $16/6 = 2.67$ instead. Its noise is $\sigma/(4\sqrt2\,h) = 0.177\,\sigma/h$, against $\sigma/(\sqrt{60}\,h) = 0.129\,\sigma/h$ for the line. So the line through the nine readings has less noise and less truncation error. The last four lines of the output agree: 0.0142 m/s for the line through 9 points, against 0.0194 m/s. The line through 13 points gives 0.0102 m/s, about half the error of the best central difference.

This local line is the simplest *Savitzky-Golay filter* [@savitzky1964]. A local polynomial of higher degree reduces the truncation error further. The interpolating spline of @sec:drv-interpolation is the wrong tool here. It passes through every noisy point, and its slope weights amplify the noise more than a central difference does.

::: figure fig:drv-noise {fig=f5-04-noise width=1}
The velocity of a simulated mass on a spring, $0.1 \sin 2\pi t$ m, from positions read every 0.01 s with a noise of 1 mm. The readings are simulated, with the noise of the test in examples/F5/diff. (a) Over the first second. The black curve is the true velocity, and the hollow dots are the central differences with $h = 0.01$ s. The accent dots are the slopes of lines through 13 readings. (b) The root mean square error over three periods against the half width $H$ of the window. $H$ is $h$ for a central difference and $mh$ for a line. Hollow dots: central differences. Accent dots: lines through the window. The dashed curves are the predictions from @eq:drv-noise, @eq:drv-central-error and @eq:drv-line-bias.
:::

## The second derivative

An acceleration from positions fares worse. With $h = 0.01$ s, @eq:drv-noise gives the noise $\sqrt6\,\sigma/h^2 = 24.5$ m/s². The amplitude of the acceleration is only $A\omega^2 = 3.95$ m/s². The truncation error of @eq:drv-second is $h^2 \lvert f'''' \rvert/12$. The sum $h^2\lvert f'''' \rvert/12 + \sqrt6\,\sigma/h^2$ is smallest where both terms are equal, at

$$ h = \left(\frac{12\sqrt6\,\sigma}{\lvert f'''' \rvert}\right)^{1/4}. $$

With $\lvert f'''' \rvert \le A\omega^4 = 156$ m/s⁴, this is 0.117 s, about twelve sampling intervals. Each term is then 0.18 m/s², and their sum is 9 percent of the amplitude. Each derivative of measured data costs accuracy, and the second costs more than the first. That is one reason why a phone carries an accelerometer, which measures the acceleration itself. The lab of the next section uses it.

::: check chk:drv-noisy
1. Readings with $\sigma = 2$ mm are taken every 0.02 s. What is the noise of the central difference with the step $h = \Delta t$? With $h = 4\,\Delta t$?
2. For the line through five readings, $m = 2$, find the standard deviation of the slope in units of $\sigma/h$.
3. If $\sigma$ grows by a factor of 8, by what factor does the best step of @eq:drv-noisy-step grow?
:::
