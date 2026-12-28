---
title: A comet for ten years
---

@sec:ode-adaptive followed Encke round the Sun by itself, as Chapter 3 did. The real comet also feels the planets, the push of its own gas and a small correction from relativity. This section adds them one at a time. Each model starts from the state of the comet on 1 January 2017, and is compared with the positions of JPL Horizons for ten years.

## The equations of motion

The data set `horizons-encke` gives positions and velocities from the barycentre of the Solar System, the centre of mass of the Sun and the planets. In these coordinates every body moves, the Sun as well. Body $i$ at the position $\mathbf{r}_i$ is pulled by every other body $j$:

$$ \mathbf{r}_i'' = \sum_{j \ne i} \frac{GM_j\,(\mathbf{r}_j - \mathbf{r}_i)}{|\mathbf{r}_j - \mathbf{r}_i|^3}. $$ {#eq:ode-nbody}

The bodies are the Sun and the eight planets. Each planet stands for the barycentre of the planet and its moons, with their total $GM$. The values of $GM$ come from the ephemeris DE440 [@park2021], in $\mathrm{km^3/s^2}$, and the code turns them into $\mathrm{au^3/day^2}$. The comet obeys the same sum. Its own mass is far too small to pull anything back.

The state holds the position and the velocity of each body, and then those of the comet. With the Sun and the eight planets that is 60 numbers, as in @sec:ode-first-order. The function `Gravity` returns the right side of the system for any list of bodies:

```go file=examples/F5/rk4/encke.go region=gravity
// Gravity returns the right side of the equations of motion of the bodies
// with the parameters gm (in au³/day²) and of a comet. The state holds the
// position and the velocity of each body and then of the comet, 6 numbers for
// each. Every body pulls every other one and the comet. The comet has no mass,
// so it pulls nothing.
func Gravity(gm []float64) Func {
    nb := len(gm)
    return func(t float64, y, dy []float64) {
        for i := 0; i <= nb; i++ {
            copy(dy[6*i:6*i+3], y[6*i+3:6*i+6])
            dy[6*i+3], dy[6*i+4], dy[6*i+5] = 0, 0, 0
            for j := 0; j < nb; j++ {
                if j == i {
                    continue
                }
                dx := y[6*j] - y[6*i]
                dyy := y[6*j+1] - y[6*i+1]
                dz := y[6*j+2] - y[6*i+2]
                r2 := dx*dx + dyy*dyy + dz*dz
                s := gm[j] / (r2 * math.Sqrt(r2))
                dy[6*i+3] += s * dx
                dy[6*i+4] += s * dyy
                dy[6*i+5] += s * dz
            }
        }
    }
}
```

The program starts from the first row of the data. It steps the state with the solver of @sec:ode-adaptive, and stops at every row to compare. The error at a row is the distance between two positions relative to the Sun. One is the computed comet minus the computed Sun. The other is the comet of Horizons minus the Sun of Horizons.

## The Sun, Jupiter and Saturn

The first test takes the Sun by itself, then adds Jupiter, then Saturn, with the tolerance $10^{-12}$:

```go file=examples/F5/rk4/encke_test.go region=comet
func ExampleRun() {
    data, err := ReadVectors(vectors)
    if err != nil {
        fmt.Println(err)
        return
    }
    fmt.Println("bodies                  steps  error (km) after 1 y      5 y       10 y")
    for _, b := range [][]string{{"sun"}, {"sun", "jupiter"}, {"sun", "jupiter", "saturn"}} {
        tr := Run(data, Model{Bodies: b}, 0, 1e-12)
        fmt.Printf("%-22s  %5d  %18.0f  %9.0f  %9.0f\n", strings.Join(b, " + "), tr.Steps, tr.Err[36], tr.Err[182], tr.Err[365])
    }
    // Output:
    // bodies                  steps  error (km) after 1 y      5 y       10 y
    // sun                      2121               33967    1298316   42058577
    // sun + jupiter            1618                8418      85538    1446915
    // sun + jupiter + saturn   1425                8104      94404    1448697
}
```

With the Sun by itself, the comet is 34,000 km off after one year and 42 million km off after ten. Year by year, the error grows from 1.4 million km after five years to 8.1 million km after six (@sec:ode-encke-lab). Between the two, in January 2022, the comet passes 0.91 au from Jupiter. That is its closest approach to Jupiter in the decade. A model without Jupiter misses the pull that it feels there.

Jupiter cuts the error after ten years to 1.45 million km, 29 times less. Saturn hardly changes the end. It lowers the error at some rows and raises it at others. Clairaut needed both giants for Halley's comet, whose orbit reaches beyond Neptune. Encke never goes beyond 4.1 au from the Sun. Its orbit lies inside that of Jupiter, and crosses the orbits of the four inner planets.

The runs with more bodies take fewer steps, 1618 and 1425 against 2121. That is a property of the error measure of the solver, and @sec:ode-encke-lab explains it.

## The pulls on the comet

What matters for the error is how the comet moves relative to the Sun. A planet moves both, so its share is the difference between its pull on the comet and its pull on the Sun:

$$ \mathbf{a}_j = GM_j\left(\frac{\mathbf{r}_j - \mathbf{r}}{|\mathbf{r}_j - \mathbf{r}|^3} - \frac{\mathbf{r}_j - \mathbf{r}_\odot}{|\mathbf{r}_j - \mathbf{r}_\odot|^3}\right). $$ {#eq:ode-planet-pull}

Here $\mathbf{r}$ is the position of the comet and $\mathbf{r}_\odot$ that of the Sun. Far from the planet, the two terms nearly cancel. When the comet is far from a planet, the second term, the pull of the planet on the Sun, can be the larger.

@tbl:ode-pulls gives the sizes of the accelerations at two rows of the data, from the positions of Horizons. The first row is three days after the perihelion of March 2017. The second is the row nearest to Jupiter, in January 2022.

| Source | 12 March 2017, $r = 0.340$ au | 25 January 2022, $r = 4.098$ au |
| --- | --- | --- |
| Sun | $5.13 \times 10^{-2}$ | $3.53 \times 10^{-4}$ |
| Mercury | $6.19 \times 10^{-9}$ | $8.93 \times 10^{-9}$ |
| Venus | $6.55 \times 10^{-8}$ | $2.75 \times 10^{-8}$ |
| Earth | $2.37 \times 10^{-8}$ | $1.80 \times 10^{-8}$ |
| Mars | $2.27 \times 10^{-10}$ | $8.13 \times 10^{-10}$ |
| Jupiter | $2.43 \times 10^{-8}$ | $6.57 \times 10^{-6}$ |
| Saturn | $5.68 \times 10^{-10}$ | $2.49 \times 10^{-8}$ |
| Uranus | $1.96 \times 10^{-11}$ | $1.82 \times 10^{-10}$ |
| Neptune | $7.46 \times 10^{-12}$ | $1.14 \times 10^{-10}$ |
| jets | $1.82 \times 10^{-8}$ | $6.38 \times 10^{-15}$ |
| relativity | $3.52 \times 10^{-9}$ | $3.28 \times 10^{-12}$ |

: The accelerations of comet 2P/Encke relative to the Sun, in $\mathrm{m/s^2}$, at two rows of the data set horizons-encke. For a planet, the size of @eq:ode-planet-pull. The jets and relativity are the terms of @eq:ode-jets and @eq:ode-gr. {#tbl:ode-pulls}

On 12 March 2017 the Sun pulls 780,000 times harder than Venus, the strongest planet there. Venus is then 0.40 au from the comet, and the Earth 0.66 au. In January 2022 Jupiter is 0.91 au away. Its pull is 1.86 percent of the Sun's, larger than all the other planets together. Every planet is a small force, yet @sec:ode-encke-lab shows that leaving out any one of them costs thousands of km.

## The jets

Near the Sun, ice on the nucleus turns to gas. The gas leaves mostly from the side that faces the Sun, and pushes the comet as a rocket. Marsden, Sekanina and Yeomans [@marsden1973] wrote the push as

$$ \mathbf{a}_\mathrm{jet} = g(r)\,\bigl(A_1\hat{\mathbf{r}} + A_2\hat{\mathbf{t}}\bigr), \qquad g(r) = \alpha \left(\frac{r}{r_0}\right)^{-m}\left[1 + \left(\frac{r}{r_0}\right)^{n}\right]^{-k}. $$ {#eq:ode-jets}

Here $\hat{\mathbf{r}}$ points away from the Sun. The unit vector $\hat{\mathbf{t}}$ lies in the plane of the orbit, at right angles to $\hat{\mathbf{r}}$, on the side of the motion. The function $g(r)$ follows the rate at which water ice turns to gas. Its constants are $r_0 = 2.808$ au, $m = 2.15$, $n = 5.093$ and $k = 4.6142$. The factor $\alpha = 0.1112620426$ makes $g(1\ \mathrm{au}) = 1$.

Inside $r_0$, $g$ falls roughly as $r^{-2.15}$. Beyond it, the bracket cuts it off fast, since ice hardly turns to gas there. The values $A_1 = 8.711928501725 \times 10^{-11}\ \mathrm{au/day^2}$ and $A_2 = 3.211550356355 \times 10^{-12}\ \mathrm{au/day^2}$ come from the orbit solution of JPL [@horizons2026]. JPL fits them to the observed positions of the comet, together with its orbit.

At 1 au the push is about $1.75 \times 10^{-9}\ \mathrm{m/s^2}$. On 12 March 2017, near perihelion, it is $1.82 \times 10^{-8}\ \mathrm{m/s^2}$, $3.55 \times 10^{-7}$ of the Sun's pull. In January 2022 it is 2.9 million times weaker. The part along $\hat{\mathbf{t}}$ changes the energy of the orbit, and with it the period.

## Relativity

General relativity changes the pull of the Sun slightly. To the first order in $\mu/(c^2 r)$ and $v^2/c^2$, it adds

$$ \mathbf{a}_\mathrm{GR} = \frac{\mu}{c^2 r^3}\left[\left(\frac{4\mu}{r} - v^2\right)\mathbf{r} + 4(\mathbf{r}\cdot\mathbf{v})\,\mathbf{v}\right]. $$ {#eq:ode-gr}

Here $\mathbf{r}$ and $\mathbf{v}$ are the position and the velocity of the comet relative to the Sun. As before, $\mu$ is $GM$ of the Sun, and $c$ is the speed of light. The formula treats the Sun as a point mass at rest. It leaves out the corrections of relativity for the planets. On 12 March 2017 the term is $6.86 \times 10^{-8}$ of the pull of the Sun. The same term turns the perihelion of Mercury by 43 seconds of arc a century.

Both small forces enter the model as functions of the position and velocity of the comet relative to the Sun:

```go file=examples/F5/rk4/encke.go region=forces
// Jets returns the push of the gas that the Sun boils off the comet, in the
// model of Marsden, Sekanina and Yeomans (1973) with the parameters of the
// orbit solution of JPL. The push has a part A1 g(r) away from the Sun and a
// part A2 g(r) along the orbit, at right angles to r. The function g(r) is 1
// at about 1 au and falls fast beyond 3 au. r and v are relative to the Sun.
func Jets(r, v [3]float64) [3]float64 {
    const a1, a2 = 8.711928501725e-11, 3.211550356355e-12 // au/day²
    d := math.Sqrt(r[0]*r[0] + r[1]*r[1] + r[2]*r[2])
    q := d / 2.808
    g := 0.1112620426 * math.Pow(q, -2.15) * math.Pow(1+math.Pow(q, 5.093), -4.6142)
    h := cross(r, v)
    t := cross(h, r)
    tn := math.Sqrt(t[0]*t[0] + t[1]*t[1] + t[2]*t[2])
    var a [3]float64
    for i := range 3 {
        a[i] = g * (a1*r[i]/d + a2*t[i]/tn)
    }
    return a
}

// Relativity returns the first correction of general relativity to the pull
// of the Sun, with the parameter mu = GM of the Sun in au³/day²:
// mu/(c² r³) ((4 mu/r - v²) r + 4 (r·v) v).
func Relativity(mu float64, r, v [3]float64) [3]float64 {
    r2 := r[0]*r[0] + r[1]*r[1] + r[2]*r[2]
    d := math.Sqrt(r2)
    v2 := v[0]*v[0] + v[1]*v[1] + v[2]*v[2]
    rv := r[0]*v[0] + r[1]*v[1] + r[2]*v[2]
    s := mu / (C * C * r2 * d)
    var a [3]float64
    for i := range 3 {
        a[i] = s * ((4*mu/d-v2)*r[i] + 4*rv*v[i])
    }
    return a
}

func cross(a, b [3]float64) [3]float64 {
    return [3]float64{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}
```

The model adds them to the gravity of the bodies, for the comet only:

```go file=examples/F5/rk4/encke.go region=model
// Func returns the right side of the equations of motion of the model. The
// comet is the last body of the state.
func (m Model) Func() Func {
    gm := make([]float64, len(m.Bodies))
    for i, b := range m.Bodies {
        gm[i] = gmAU(GM[b])
    }
    pull, c := Gravity(gm), 6*len(gm)
    return func(t float64, y, dy []float64) {
        pull(t, y, dy)
        var r, v [3]float64
        for i := range 3 {
            r[i], v[i] = y[c+i]-y[i], y[c+3+i]-y[3+i]
        }
        var a, b [3]float64
        if m.Jets {
            a = Jets(r, v)
        }
        if m.Relativity {
            b = Relativity(gm[0], r, v)
        }
        for i := range 3 {
            dy[c+3+i] += a[i] + b[i]
        }
    }
}
```

## The full model

The test `ExampleRun_lab` of @sec:ode-encke-lab builds up the model with the tolerance $10^{-12}$. @tbl:ode-models collects its errors after ten years, with those of `ExampleRun`.

| Model | Steps | Error after 10 years (km) |
| --- | --- | --- |
| Sun | 2121 | 42,058,577 |
| Sun and Jupiter | 1618 | 1,446,915 |
| Sun, Jupiter and Saturn | 1425 | 1,448,697 |
| Sun and the eight planets | 6461 | 25,741 |
| and the jets | 6461 | 1132 |
| and relativity | 6461 | 114 |

: The error of the computed comet after ten years, against horizons-encke, with the adaptive step and the tolerance $10^{-12}$. {#tbl:ode-models}

All eight planets bring the error down to 25,741 km. The jets, at most $3.55 \times 10^{-7}$ of the Sun's pull, cut it 23 times, to 1132 km. Relativity, at most $6.86 \times 10^{-8}$ of it, cuts it ten times more, to 114 km. @fig:ode-comet (a) shows the three errors against time.

::: figure fig:ode-comet {fig=f5-06-comet width=1}
Comet 2P/Encke with the Sun and the eight planets, against the data set horizons-encke, with the tolerance $10^{-12}$. (a) The error of the computed position on a logarithmic scale. The curves show the planets only (dashed), with the jets (black), and with the jets and relativity (in colour). Errors below 1 km are left out. The band marks the uncertainty of the position from Horizons, 100 to 500 km. (b) The sizes of the accelerations of the comet relative to the Sun at each row of the data. They are the pull of the Sun, the shares of Jupiter and Venus by @eq:ode-planet-pull, the jets and relativity.
:::

The errors jump at the perihelia of June 2020 and October 2023. The jets and relativity act mostly there, as @fig:ode-comet (b) shows. Yet the jump is large even for an error made earlier. Most of the error lies along the orbit: the computed comet is a little ahead of the true one, or behind it. At perihelion the comet moves at 69 km/s, and at aphelion at 5.7 km/s. The same lead or lag in time is then 12 times as many km at perihelion.

At the last row, on 30 December 2026, the comet is 0.998 au from the Sun and moves at 37 km/s. The error of 114 km lies along the orbit, behind. The computed comet is 3.1 s late. Without the jets and relativity it is 694 s early.

How good is 114 km? The orbit of the comet is fitted to observations, and is itself uncertain. Horizons gives the uncertainty of its position as 96 to 476 km over the decade, one standard deviation. The code agrees with Horizons more closely than Horizons knows the comet. That tests the code against the model of JPL, not against the sky. The lab of @sec:ode-encke-lab asks how much of the 114 km comes from the model, and how much from the steps.

::: check chk:ode-comet
1. Use @tbl:ode-pulls. In January 2022, what fraction of the pull of the Sun is the share of Jupiter? Which other planet comes next?
2. With $g(1\ \mathrm{au}) = 1$ and 1 au/day² $= 20.04\ \mathrm{m/s^2}$, find the push of the jets along $\hat{\mathbf{r}}$ at 1 au in $\mathrm{m/s^2}$.
3. The error of the full model after ten years is 114 km along the orbit, where the comet moves at 37 km/s. How late is the computed comet? How many km would the same delay be at perihelion, at 69 km/s?
:::
