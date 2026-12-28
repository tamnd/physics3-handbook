---
title: "Lab: Encke against JPL"
---

@sec:ode-comet built a model of the comet that stays within 114 km of Horizons for ten years. This lab takes the model apart. It asks which pieces matter, how much of the 114 km is the model and how much the steps, and what the accuracy costs. The data are real: the positions of JPL Horizons in the data set `horizons-encke`.

::: lab lab:ode-encke (Encke against JPL) {kind=data data=horizons-encke}
*Goal.* Follow comet 2P/Encke for ten years with models of growing detail. Find which bodies and forces matter, and how far the error of the steps reaches. Find the cheapest way to a given accuracy.

*Data.* The file `extract/vectors.csv` of the data set `horizons-encke`. It holds 366 rows for each body, every 10 days from 1 January 2017 to 30 December 2026. Each row gives the position in au and the velocity in au/day of the comet, the Sun or a planet. The coordinates are those of the barycentre of the Solar System and the ecliptic of J2000. The planets come from the ephemeris DE441, and the comet from the orbit solution of JPL [@horizons2026]. Positions are rounded to $10^{-10}$ au, about 15 m.

*Steps.*

1. In the folder `examples` of the handbook, run `go run ./F5/encke`. The program follows the comet about the Sun by itself. It prints the distance from the Sun and the error at the start of each year.
2. Add the planets with `-planets jupiter`, then `-planets jupiter,saturn`, then `-planets all`. Note the error after ten years and the number of steps.
3. Add the jets with `-jets`, and then relativity with `-gr`. Try `-planets all -gr` without the jets as well.
4. Leave out one planet at a time from the full model. For example, `-planets mercury,venus,earth,mars,saturn,uranus,neptune -jets -gr` leaves out Jupiter. Rank the planets by the error that each leaves.
5. With the full model, change the tolerance with `-tol 1e-10`, `-tol 1e-13` and `-tol 1e-14`. Then take fixed RK4 steps with `-h 1`, `-h 0.5`, `-h 0.25`, `-h 0.125` and `-h 0.0625`, in days.
6. Count the slopes of each run. An adaptive step tries a doubled RK4 step, 12 slopes, whether it is kept or lost. A fixed step takes 4. Plot the error after ten years against the slopes.
:::

The command reads the flags into a model, and runs it with `Run` of @sec:ode-comet:

```go file=examples/F5/encke/encke.go region=model
// model builds the model from the flags: the Sun, the planets named in the
// comma list (or all eight), and the two small forces.
func model(list string, jets, gr bool) (rk4.Model, error) {
    m := rk4.Model{Bodies: []string{"sun"}, Jets: jets, Relativity: gr}
    if list == "all" {
        m.Bodies = append(m.Bodies, planets...)
        return m, nil
    }
    for _, p := range strings.Split(list, ",") {
        if p == "" {
            continue
        }
        if _, ok := rk4.GM[p]; !ok || p == "sun" {
            return m, fmt.Errorf("unknown planet %q", p)
        }
        m.Bodies = append(m.Bodies, p)
    }
    return m, nil
}
```

```go file=examples/F5/encke/encke.go region=report
// report prints the distance from the Sun and the error of the position at
// the start of each year, then the work done.
func report(w io.Writer, data map[string][]rk4.Vector, m rk4.Model, h, tol float64) {
    tr := rk4.Run(data, m, h, tol)
    fmt.Fprintln(w, "year  r (au)  error (km)")
    for i := 0; i <= 10; i++ {
        k := min(int(math.Round(float64(i)*365.25/10)), len(tr.JD)-1)
        fmt.Fprintf(w, "%4.1f  %6.3f  %10.0f\n", (tr.JD[k]-tr.JD[0])/365.25, tr.R[k], tr.Err[k])
    }
    fmt.Fprintf(w, "%d steps, %d lost, error after ten years %.0f km\n", tr.Steps, tr.Lost, tr.Err[len(tr.Err)-1])
}
```

## The model, piece by piece

Step 1, with the Sun by itself, prints

    year  r (au)  error (km)
     0.0   1.393           0
     1.0   3.381       36201
     2.0   4.067      173368
     3.0   2.521      442309
     4.0   2.653      284225
     5.0   4.079     1386214
     6.0   3.298     8099709
     7.0   1.608    23539838
     8.0   3.904     5594242
     9.0   3.747     7306732
    10.0   0.784    42058577
    2121 steps, 0 lost, error after ten years 42058577 km

The column $r$ is the distance of the computed comet from the Sun. In the last row it is 0.784 au, while the comet of Horizons is 0.998 au from the Sun. The error grows fivefold from year 5 to year 6, across the pass by Jupiter in January 2022.

The full model of step 3, `-planets all -jets -gr`, prints

    year  r (au)  error (km)
     0.0   1.393           0
     1.0   3.381           1
     2.0   4.066           3
     3.0   2.519           8
     4.0   2.654           7
     5.0   4.087           5
     6.0   3.348          16
     7.0   1.479          42
     8.0   3.881          11
     9.0   3.788          24
    10.0   0.998         114
    6461 steps, 1 lost, error after ten years 114 km

The error is largest when the comet is close to the Sun, at $r = 1.479$ au and 0.998 au, and smallest near aphelion. That is the lag in time of @sec:ode-comet, turned into km by the speed of the comet.

The order of the pieces matters. With the planets and relativity but no jets, the error after ten years is 24,498 km, against 25,741 km without both. Relativity seems to do little. Added after the jets, it cuts the error from 1132 km to 114 km. A small term shows only once the larger errors are gone.

## Which planets matter

The test `ExampleRun_lab` runs the ladder of @tbl:ode-models, and then the full model with each planet left out in turn:

```go file=examples/F5/rk4/encke_test.go region=lab
func ExampleRun_lab() {
    data, err := ReadVectors(vectors)
    if err != nil {
        fmt.Println(err)
        return
    }
    planets := []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
    all := append([]string{"sun"}, planets...)
    cases := []struct {
        name string
        m    Model
    }{
        {"Sun, Jupiter, Saturn", Model{Bodies: []string{"sun", "jupiter", "saturn"}}},
        {"eight planets", Model{Bodies: all}},
        {"and jets", Model{Bodies: all, Jets: true}},
        {"and relativity", Model{Bodies: all, Jets: true, Relativity: true}},
    }
    for i, p := range planets {
        b := append([]string{"sun"}, planets[:i]...)
        b = append(b, planets[i+1:]...)
        cases = append(cases, struct {
            name string
            m    Model
        }{"full, without " + p, Model{Bodies: b, Jets: true, Relativity: true}})
    }
    fmt.Println("model                    steps  error (km) after 10 y")
    for _, c := range cases {
        tr := Run(data, c.m, 0, 1e-12)
        fmt.Printf("%-23s  %5d  %9.0f\n", c.name, tr.Steps, tr.Err[365])
    }
    // Output:
    // model                    steps  error (km) after 10 y
    // Sun, Jupiter, Saturn      1425    1448697
    // eight planets             6461      25741
    // and jets                  6461       1132
    // and relativity            6461        114
    // full, without mercury     3083      12557
    // full, without venus       6461     663706
    // full, without earth       6463     732563
    // full, without mars        6463      89524
    // full, without jupiter     6473   43307531
    // full, without saturn      6516      20251
    // full, without uranus      6700       2954
    // full, without neptune     7136       4336
}
```

Jupiter matters most: without it the comet is 43 million km off, as far off as with the Sun by itself. Then come the Earth with 733,000 km and Venus with 664,000 km. Mars, Saturn and Mercury follow, with 90,000, 20,000 and 12,600 km. The two outer giants leave 2954 and 4336 km. Even Uranus, with a share of $1.8 \times 10^{-10}\ \mathrm{m/s^2}$ in @tbl:ode-pulls, leaves 26 times the error of the full model.

The order does not follow the sizes in @tbl:ode-pulls. Mars has the smallest share of the inner planets, yet matters more than Mercury or Saturn. Where and when a pull acts matters as much as its size. A pull that changes the period of the comet shifts every later return, and the shift builds up.

The steps change too. Without Mercury the solver needs 3083 steps, not 6461. Without Uranus it needs 6700, and without Neptune 7136. The last part of the lab explains both.

## Steps or model?

The run with the full model has two kinds of error. The model leaves things out, such as the asteroids that Horizons includes. The steps add their own error, set by the tolerance. Step 5 separates the two. @tbl:ode-cost gives the output of `ExampleRun_cost`, which repeats the runs of step 5 with the tolerance $10^{-9}$ as well:

```go file=examples/F5/rk4/encke_test.go region=cost
func ExampleRun_cost() {
    data, err := ReadVectors(vectors)
    if err != nil {
        fmt.Println(err)
        return
    }
    planets := []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
    full := Model{Bodies: append([]string{"sun"}, planets...), Jets: true, Relativity: true}
    fmt.Println("step              steps  lost  slopes  error (km) after 10 y")
    for _, tol := range []float64{1e-9, 1e-10, 1e-11, 1e-12, 1e-13, 1e-14} {
        tr := Run(data, full, 0, tol)
        fmt.Printf("tolerance %5.0e  %6d  %4d  %6d  %9.0f\n", tol, tr.Steps, tr.Lost, 12*(tr.Steps+tr.Lost), tr.Err[365])
    }
    for _, h := range []float64{1, 0.5, 0.25, 0.125, 0.0625} {
        tr := Run(data, full, h, 0)
        fmt.Printf("fixed %6.4f d   %6d  %4d  %6d  %9.0f\n", h, tr.Steps, 0, 4*tr.Steps, tr.Err[365])
    }
    // Output:
    // step              steps  lost  slopes  error (km) after 10 y
    // tolerance 1e-09    1803    28   21972      89343
    // tolerance 1e-10    2717     5   32664      10690
    // tolerance 1e-11    4158     2   49920       1125
    // tolerance 1e-12    6461     1   77544        114
    // tolerance 1e-13   10163     1  121968         13
    // tolerance 1e-14   15985     2  191844          3
    // fixed 1.0000 d     3650     0   14600     143763
    // fixed 0.5000 d     7300     0   29200       4589
    // fixed 0.2500 d    14600     0   58400        148
    // fixed 0.1250 d    29200     0  116800          4
    // fixed 0.0625 d    58400     0  233600          2
}
```

| Step | Steps | Lost | Slopes | Error after 10 years (km) |
| --- | --- | --- | --- | --- |
| $\mathrm{Tol} = 10^{-9}$ | 1803 | 28 | 21,972 | 89,343 |
| $\mathrm{Tol} = 10^{-10}$ | 2717 | 5 | 32,664 | 10,690 |
| $\mathrm{Tol} = 10^{-11}$ | 4158 | 2 | 49,920 | 1125 |
| $\mathrm{Tol} = 10^{-12}$ | 6461 | 1 | 77,544 | 114 |
| $\mathrm{Tol} = 10^{-13}$ | 10,163 | 1 | 121,968 | 13 |
| $\mathrm{Tol} = 10^{-14}$ | 15,985 | 2 | 191,844 | 3 |
| $h = 1$ day | 3650 | 0 | 14,600 | 143,763 |
| $h = 0.5$ day | 7300 | 0 | 29,200 | 4589 |
| $h = 0.25$ day | 14,600 | 0 | 58,400 | 148 |
| $h = 0.125$ day | 29,200 | 0 | 116,800 | 4 |
| $h = 0.0625$ day | 58,400 | 0 | 233,600 | 2 |

: The full model of the comet with the adaptive step and with fixed RK4 steps, against horizons-encke. An adaptive step costs 12 slopes, kept or lost, and a fixed step 4. {#tbl:ode-cost}

Down to $10^{-13}$, each tenfold cut of the tolerance cuts the error by a factor of 8 to 10. Each halving of the fixed step from 1 day to 0.25 days cuts it by about 31. Both series end at 2 to 3 km, where they almost stop falling. That floor is the difference between this model and the model of Horizons. Above it, the error is mostly the error of the steps.

So the 114 km of the full model are almost all the error of the steps, at the tolerance $10^{-12}$. The model itself agrees with Horizons to a few km. The run with $h = 1/16$ day is never more than 6 km off, and ends 2 km off. The rest of the difference has several possible sources. Horizons adds the sixteen largest asteroids, and treats the planets with relativity as well. Its integrator and constants differ from these. The lab does not separate them.

A fixed step of RK4 has order 4, and its global error is at most $Ch^4$ (@sec:ode-runge-kutta). Here halving the step cuts the error by about 31, closer to $2^5 = 32$ than to 16. A bound of order 4 does not forbid a faster fall over a range of steps. It only promises that the error falls at least that fast once the step is short.

## The cost {#sec:ode-encke-cost}

@fig:ode-lab (a) plots the error against the slopes. For the full model the fixed step is the cheaper of the two. With 116,800 slopes it ends 4 km off. The adaptive step with $10^{-13}$ spends 121,968 slopes for 13 km.

::: figure fig:ode-lab {fig=f5-06-lab width=1}
The cost of the full model of comet 2P/Encke, from the runs of @tbl:ode-cost. (a) The error after ten years against the slopes computed, both on logarithmic scales. The curves show the adaptive step with the tolerances $10^{-9}$ to $10^{-14}$ (in colour), and fixed RK4 steps of 1 day to 1/16 day (black). (b) The step that the solver holds for the next step, in days on a logarithmic scale, with the tolerance $10^{-12}$. The curves show the Sun by itself (black) and the full model (in colour).
:::

This turns round the result of @sec:ode-adaptive, where the adaptive step was 16 times cheaper (@exr:ode-tol-steps). The reason is in the error measure of the solver. It compares the error of the whole state with the length of the whole state. The comet is only 6 of the 60 numbers.

@fig:ode-lab (b) shows the consequence. With the Sun by itself, the step follows the comet. It falls to 0.15 days at perihelion. Far from the Sun it grows to about 10 days, where the rows of the data cut it short. In the full model it stays between 0.38 and 0.80 days for the whole decade. It swings up and down 43 times, about once every 86 days. Mercury goes round the Sun in 88 days, and its error sets the step everywhere. The perihelion of the comet hardly shows. Without Mercury the solver needs half the steps. A step that hardly changes gains nothing from adapting. Each adaptive step costs 12 slopes against 4, so the fixed step wins.

The length of the state plays a part too. Uranus and Neptune are 20 and 30 au from the barycentre, and dominate the length of the state. At the start it is 37.83 au, counting the velocities in au/day. Without Neptune it is 23.11 au. The same error is then a larger fraction of the state, so the solver shortens its steps. The steps go as the fifth root of the tolerance. So they should grow in number by $(37.83/23.11)^{1/5} = 1.1036$, to 7130. The run takes 7136. With the Sun by itself, the state is 1.40 au long, and Jupiter makes it 5.63 au. That is why the run with Jupiter took fewer steps, 1618 against 2121. The fifth root predicts 1605.

A better measure of the error would weigh each body by its own scale, or watch the comet by itself. For that reason, library codes accept a tolerance for each component of the state. The adaptive step pays when the time scale of the whole system changes along the run. It loses when one fast body sets the step for all of them.

## What the agreement means

The model reproduces Horizons to a few km, with steps short enough. Horizons knows the comet only to 96 to 476 km. Both numbers are true, and they answer different questions. The first tests the code and the model against the model of JPL. The second says how well the observations fix the orbit of the real comet.

Your runs should give the numbers of this section, since the code and the data are the same. On another processor the last digit may differ, since Go may fuse a multiplication and an addition into one rounding. A run on other data, such as a later orbit solution or another comet, will differ. Fetch it from Horizons with the same options, and compare the floor of the errors with the uncertainty that Horizons gives.
