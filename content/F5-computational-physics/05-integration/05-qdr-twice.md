---
title: Integrating twice
---

An inertial navigator never sees the integrand as a formula. It gets one reading of the acceleration after another, at a fixed step, and must keep a running velocity and a running position. The rule hardly matters here. What matters is how the errors of the readings pass through two integrals, and how they grow with time.

## Running integrals

Let the readings $a_0, a_1, a_2, \dots$ come every $\Delta t$, and let the velocity $v_0$ at the start be known. The trapezoid rule over one step gives the velocity after each step from the one before:

$$ v_i = v_{i-1} + \frac{\Delta t}{2}\,(a_{i-1} + a_i). $$ {#eq:qdr-running}

The same rule, applied to the velocities, gives the positions from a known $x_0$. A device at rest at the start has $v_0 = 0$, and the start defines $x_0 = 0$. In Go:

```go file=examples/F5/quad/quad.go region=running
// Running returns the running integral of samples y taken every dt by the
// trapezoid rule: out[0] = 0 and out[i] = out[i-1] + dt (y[i-1] + y[i])/2.
func Running(y []float64, dt float64) []float64 {
    out := make([]float64, len(y))
    for i := 1; i < len(y); i++ {
        out[i] = out[i-1] + dt*(y[i-1]+y[i])/2
    }
    return out
}
```

The error of the rule over one step is $\Delta t^3 a''/12$, by @sec:qdr-trapezoid. With readings every 0.01 s and an acceleration that changes over a tenth of a second, it is small. The errors of the readings are much larger.

## The offset

Write each reading as the true acceleration plus two errors:

$$ a_i = a(t_i) + b + e_i, $$

where $b$ is the *offset*, the same in every reading, and $e_i$ is the random error. Take the offset first. The trapezoid rule is exact for a constant and for a straight line. So the offset adds exactly $b t$ to the velocity, and exactly $b t^2/2$ to the position:

$$ \delta v = b t, \qquad \delta x = \frac{b t^2}{2}. $$ {#eq:qdr-offset-drift}

The position error grows as the square of the time. This is the drift of the opening.

The offset can be measured while the device is at rest, where the true acceleration is 0. Let $N_\mathrm{r}$ readings at rest have the mean $\hat b$ and the standard deviation $\sigma$. Subtract $\hat b$ from every reading. What remains is the error of $\hat b$, with the standard uncertainty $u(\hat b) = \sigma/\sqrt{N_\mathrm{r}}$. By @eq:qdr-offset-drift it still adds a drift with the standard uncertainty $u(\hat b)\,t^2/2$. This holds if the offset stays the same during the motion. A change of temperature or a tilt of the device breaks that condition.

## The noise

Now the random errors. Let the $e_i$ be independent, with the mean 0 and the standard deviation $\sigma$. After $N$ steps, the velocity error is $\Delta t$ times the sum of the errors, with half weights at the two ends. Drop the half weights, which matter little for large $N$. A sum of $N$ independent errors has the variance $N\sigma^2$. So the velocity error has the variance $N\Delta t^2 \sigma^2$, and with $t = N\Delta t$,

$$ \sigma_v = \sigma\sqrt{\Delta t\, t}. $$ {#eq:qdr-noise-v}

The velocity does a *random walk*: its error grows as the square root of the time.

The position is $\Delta t$ times the sum of the velocities. The error $e_i$ enters every velocity after step $i$, so it enters the position $N - i$ times. The position error is therefore $\Delta t^2 \sum_i (N - i)\, e_i$, with the variance $\Delta t^4 \sigma^2 \sum_i (N - i)^2$. The sum of the squares from 1 to $N$ is close to $N^3/3$. With $t = N\Delta t$,

$$ \sigma_x = \sigma\sqrt{\frac{\Delta t\, t^3}{3}}. $$ {#eq:qdr-noise-x}

Woodman derives @eq:qdr-offset-drift and @eq:qdr-noise-x in the same way for the accelerometers of a navigator [@woodman2007]. The formulas need independent errors. A sensor that filters its readings makes neighbouring errors correlated, and then the factors change.

## An hour at rest

The test simulates an accelerometer at rest for an hour, with the offset and noise of the phone. It is a simulation, with a fixed seed, and prints the velocity and position beside @eq:qdr-offset-drift:

```go file=examples/F5/quad/quad_test.go region=driftexample
func Example_drift() {
    // A simulated accelerometer at rest for an hour, read every 0.01 s, with
    // the offset 0.0163 m/s² and a random error of standard deviation 0.0314 m/s².
    const dt, b, sigma = 0.01, 0.0163, 0.0314
    g := splitmix{2026}
    a := make([]float64, 360001)
    for i := range a {
        a[i] = b + sigma*g.gauss()
    }
    v := Running(a, dt)
    x := Running(v, dt)
    fmt.Println("  t (s)   v (m/s)   b t    x (m)    b t²/2")
    for _, i := range []int{6000, 60000, 360000} {
        t := float64(i) * dt
        fmt.Printf("%6.0f  %7.3f  %6.3f  %8.0f  %8.0f\n", t, v[i], b*t, x[i], b*t*t/2)
    }
    // Output:
    // t (s)   v (m/s)   b t    x (m)    b t²/2
    //     60    0.983   0.978        28        29
    //    600    9.771   9.780      2920      2934
    //   3600   58.857  58.680    105830    105624
}
```

At every row the computed velocity and position lie close to $b t$ and $b t^2/2$. The differences come from the noise. After an hour, @eq:qdr-noise-v gives $\sigma_v = 0.0314 \times \sqrt{0.01 \times 3600}$ m/s $= 0.19$ m/s. The velocity differs from $b t$ by 0.18 m/s, one standard deviation. @eq:qdr-noise-x gives $\sigma_x = 392$ m, and the position differs from $b t^2/2$ by 206 m.

So the offset does the harm. Measured over 3.25 s at rest, it carries $u(\hat b) = 0.0314/\sqrt{325} = 0.0017$ m/s², which still drifts 11 km in the hour. Compare the two drifts that remain after the offset is subtracted. Divide $u(\hat b)\,t^2/2$ by $\sigma_x$, with $u(\hat b) = \sigma/\sqrt{N_\mathrm{r}}$, and write $T_\mathrm{r} = N_\mathrm{r}\Delta t$ for the time at rest. The ratio is

$$ \frac{u(\hat b)\,t^2/2}{\sigma_x} = \frac{\sqrt3}{2}\sqrt{\frac{t}{T_\mathrm{r}}}. $$ {#eq:qdr-drift-ratio}

The two are equal when the motion lasts $\tfrac43$ times as long as the rest that measured the offset. In a longer motion, the residual offset wins. To keep the drift down, measure the offset at rest for longer than the motion. A walking navigator does this at every step. Each time the foot is flat on the ground, it knows that the velocity is 0, and it resets the integral [@woodman2007].

## Integration smooths

The derivative of noisy data is noisier than the data (@sec:drv-noisy-data). The integral is the other way round. Each step adds one reading times $\Delta t$, and the random errors partly cancel in the sum. Over the 0.75 s of the phone's motion, the noise of 0.0314 m/s² in each reading leaves $\sigma_v = 0.0027$ m/s and $\sigma_x = 0.0012$ m. The phone reaches 1.18 m/s and moves 0.36 m. So the noise is 0.2 percent of the speed and 0.3 percent of the distance. Each reading carries noise of 0.2 percent of the push's peak and 1.3 percent of the friction. What spoils an integral is the error that does not average out: the offset.

::: check chk:qdr-twice
1. An accelerometer has the offset 0.01 m/s². After how long has the position drifted by 1 m? By 1 km?
2. Readings every 0.002 s carry noise of 0.05 m/s². Find $\sigma_v$ and $\sigma_x$ after 10 s.
3. The offset is measured for 2 s at rest, and the motion lasts 8 s. Which drift is larger, that of the residual offset or that of the noise, and by how much?
:::
