---
title: "Lab: the angle of a hanging weight"
---

A weight hangs on a string. A second string pulls it sideways, over a pulley, with a second weight on its end. At what angle does the first string come to rest? The balance of forces gives an equation with no closed solution, so the angle is a root. This lab predicts it with `Safe` and sets it against readings. The readings printed here are simulated, not measured: the program adds a random error of 1° to the predicted angles. With your own kit, replace them with your readings.

::: lab lab:rts-hanging-weight (The angle of a hanging weight) {kind=home kit=kitchen}
*Goal.* Predict the angle of a hanging weight pulled sideways over a pulley as a root of the balance of torques. Compare the prediction with readings for five pulling weights, and with the rule $\tan\theta = M/m$ of a horizontal pull.

*Kit.* A thin string about 1.5 m long. A weight of about 200 g, such as a bag of coins or a small bottle of water. Five pulling weights from 50 to 250 g. A small pulley, or a smooth round rod, fixed at the height of the hanging point and about 0.8 m from it. A kitchen scale that reads to 1 g, a tape measure, and a protractor or the angle app of a phone.

*Steps.*

1. Weigh the hanging weight $m$ and each pulling weight $M$ to 1 g. Fix the hanging point O and the pulley P at the same height, a distance $d$ apart, and measure $d$ to 2 mm.
2. Hang $m$ from O on a string of length $l$, about 0.5 m, measured to 2 mm from O to the knot. Tie a second string to the knot, run it over the pulley, and hang $M$ from its end.
3. Let the weight come to rest. Tap the support, and read the angle of the first string from the vertical to 0.5°.
4. Lift $m$ a little and let it settle from above, then push it a little and let it settle from below. Read the angle each time. A difference between the two readings shows friction in the pulley; take their mean.
5. Repeat steps 3 and 4 for the five pulling weights.
6. Compute the predicted angles with `HangAngle`, and compare them with your readings and with $\arctan(M/m)$.

::: safety
Keep every weight under 300 g, and set the kit up over a table or a towel, not over your feet. Fix the pulley or the rod firmly, with a clamp or tape, before you hang a weight on it. Use a string that holds at least 2 kg. If you use bottles of water, close them tightly and keep them away from phones and sockets.
:::
:::

## The balance

Put O at the origin and let the first string make the angle $\theta$ with the downward vertical (@fig:rts-hang (a)). The weight is then at $W = (l\sin\theta, -l\cos\theta)$, and the pulley at $P = (d, 0)$. Three forces act on the weight: its own weight $mg$, the tension of the first string, and the tension of the second. A light string over a smooth pulley carries the tension $Mg$ all along. So the second string pulls the weight toward P with the force $Mg$.

Take torques about O, so that the tension of the first string drops out: it points at O. The weight $mg$ acts down at the horizontal distance $l\sin\theta$ from O, with the torque $mgl\sin\theta$. The pull toward P has the direction of $P - W = (d - l\sin\theta,\ l\cos\theta)$, whose length is

$$ s(\theta) = \sqrt{d^2 - 2dl\sin\theta + l^2}. $$

The torque of the pull is $Mg$ times the cross product of $W$ with the unit vector toward P. That cross product is $\bigl[l\sin\theta \cdot l\cos\theta + l\cos\theta\,(d - l\sin\theta)\bigr]/s = ld\cos\theta/s$. The two torques balance when

$$ m\sin\theta \, s(\theta) = M d\cos\theta. $$ {#eq:rts-hang}

Squaring would give an equation of degree four in $\sin\theta$, so a root finder is the plainer route. At $\theta = 0$ the left side minus the right side is $-Md < 0$. At $\theta = \pi/2$ it is $m\lvert d - l\rvert > 0$, as long as $d \ne l$. So $[0, \pi/2]$ is a bracket.

```go file=examples/F5/roots/physics.go region=hang
// HangAngle returns the angle θ from the vertical of a weight of mass m on a
// string of length l from a point O, pulled by a second string that runs to a
// small pulley at the height of O, a distance d from it, and carries a weight
// of mass mm. The torques about O balance when
//
// m sin θ · s(θ) = mm · d cos θ,   s(θ) = √(d² - 2dl sin θ + l²),
//
// with s the length of string from the weight to the pulley. For d ≠ l the
// two sides differ in sign at θ = 0 and θ = π/2, and Safe finds the root
// between.
func HangAngle(m, l, mm, d float64) (float64, int, error) {
    f := func(t float64) float64 {
        s := math.Sqrt(d*d - 2*d*l*math.Sin(t) + l*l)
        return m*math.Sin(t)*s - mm*d*math.Cos(t)
    }
    return Safe(f, 0, math.Pi/2, 1e-12)
}
```

If the pulley were far away, $s/d$ would tend to 1 and @eq:rts-hang would become $\tan\theta = M/m$, the rule of a horizontal pull. With the pulley 0.8 m away two things change. The second string rises toward P and carries part of the weight. And $s$ differs from $d$. For a small pull $s > d$, and the angle is a little smaller than the rule gives. Once $\sin\theta > l/(2d)$, here above 18.2°, $s < d$ and the angle is larger.

## Prediction and readings

Take $m = 200$ g, $l = 0.500$ m and $d = 0.800$ m. The program prints the predicted angle, the rule of a horizontal pull, and the reading for each $M$. Then it changes each input by its uncertainty and prints how far the angle for $M = 100$ g moves:

```go file=examples/F5/roots/physics_test.go region=hangexample
func ExampleHangAngle() {
    deg := 180 / math.Pi
    for i, mm := range labMasses {
        th, _, _ := HangAngle(labM, labL, mm, labD)
        flat := math.Atan(mm/labM) * deg // a horizontal pull
        fmt.Printf("M = %3.0f g: %7.4f° (tan = M/m: %6.3f°), reading %4.1f°\n", mm*1e3, th*deg, flat, labReadings[i])
    }
    // how the angle at M = 100 g moves with each input
    th, _, _ := HangAngle(labM, labL, 0.1, labD)
    for _, p := range []struct {
        name        string
        m, l, mm, d float64
    }{{"m + 1 g", labM + 0.001, labL, 0.1, labD}, {"M + 1 g", labM, labL, 0.101, labD},
        {"l + 2 mm", labM, labL + 0.002, 0.1, labD}, {"d + 2 mm", labM, labL, 0.1, labD + 0.002}} {
        t2, _, _ := HangAngle(p.m, p.l, p.mm, p.d)
        fmt.Printf("%-9s %+8.4f°\n", p.name, (t2-th)*deg)
    }
    // Output:
    // M =  50 g: 13.4019° (tan = M/m: 14.036°), reading 14.0°
    // M = 100 g: 29.6338° (tan = M/m: 26.565°), reading 29.5°
    // M = 150 g: 47.6805° (tan = M/m: 36.870°), reading 49.0°
    // M = 200 g: 61.6924° (tan = M/m: 45.000°), reading 63.0°
    // M = 250 g: 69.4129° (tan = M/m: 51.340°), reading 68.5°
    // m + 1 g    -0.1755°
    // M + 1 g    +0.3534°
    // l + 2 mm   -0.0151°
    // d + 2 mm   +0.0092°
}
```

The readings in the last column are simulated. `TestLabReadings` adds a normal error with a standard deviation of 1° to each predicted angle and rounds to 0.5°. Its generator has a fixed seed, so the readings are the same at every run. They stand in for the readings of step 3 until you make your own.

::: figure fig:rts-hang {fig=f5-03-hang width=1}
The hanging weight. (a) The weight $m$ hangs from O on a string of length $l$. The weight $M$ pulls it over the pulley P, a distance $d$ from O at the same height. $\theta$ is the angle of the first string from the vertical. (b) The angle against the pulling weight $M$, for $m = 200$ g, $l = 0.500$ m and $d = 0.800$ m. Accent curve: the root of @eq:rts-hang. Dashed curve: $\tan\theta = M/m$, a horizontal pull. Hollow dots: simulated readings, the predicted angle with a random error added by the program. The reading error of 1° is smaller than the dots.
:::

The readings differ from the roots by 0.60°, $-0.13$°, 1.32°, 1.31° and $-0.91$°. The root mean square of the differences is 0.97°, close to the 1° of the reading error. The rule $\tan\theta = M/m$ misses the readings by up to 18.0°, far outside that error (@fig:rts-hang (b)).

## How the root moves with the inputs

Each input of @eq:rts-hang has an uncertainty, and the root moves with it. Write the balance as $F(\theta; p) = 0$ for an input $p$. A small change $\delta p$ moves the root by $\delta\theta$ with $F_\theta\,\delta\theta + F_p\,\delta p = 0$, the same tangent line as in Newton's method:

$$ \delta\theta = -\frac{\partial F/\partial p}{\partial F/\partial \theta}\, \delta p. $$ {#eq:rts-root-shift}

For $M = 100$ g the root is $\theta = 29.6338°$, where $s = 0.703162$ m and $\partial F/\partial\theta = 0.112897$ kg m. The input $M$ enters as $-Md\cos\theta$, so $\partial F/\partial M = -d\cos\theta = -0.695363$ m. Then @eq:rts-root-shift gives $\delta\theta/\delta M = 0.695363/0.112897 = 6.1592$ rad/kg, or 0.3529° per gram. Solving again with $M + 1$ g gives 0.3534°, which also holds the small curvature.

Take the scale's 1 g and the tape's 2 mm as standard uncertainties, independent of each other. The program's shifts then give the standard uncertainty of the predicted angle at $M = 100$ g:

$$ u(\theta) = \sqrt{0.1755^2 + 0.3534^2 + 0.0151^2 + 0.0092^2}\ ° = 0.395°. $$

The masses dominate, and the lengths hardly matter. With the reading error of 1°, the difference between a reading and the root has the standard uncertainty $\sqrt{1^2 + 0.395^2}° = 1.075°$.

The errors of the two masses need not be independent. A scale that reads 1 percent high makes both masses 1 percent too large. Then @eq:rts-hang is unchanged, since only $M/m$ enters, and `TestHangScale` confirms that the angle does not move. So the error of the scale factor cancels, and only the independent errors of the readings of the scale remain.

## What the lab shows

The angle is a root of a smooth function with a bracket given by the physics, and `Safe` finds it in 5 to 19 evaluations. The tangent of Newton's method does a second job here: @eq:rts-root-shift tells how far the root moves when an input changes. A simple rule such as $\tan\theta = M/m$ may hold only in a limit, here a pulley far away. With the pulley at 0.8 m, the readings follow the root of the full balance.
