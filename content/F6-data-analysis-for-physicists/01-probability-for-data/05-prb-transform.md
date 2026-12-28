---
title: Quantities made from data
---

The CMS files do not measure a mass. They give, for each lepton, an energy and three components of momentum. The mass of four leptons is computed from these 16 numbers. How does it come out, and how sharp is it?

## The mass of four leptons

A particle that decays at rest gives all its rest energy to its products. Their energies add up to $mc^2$, and their momenta cancel. Seen from a moving frame, the energies are larger and the momenta no longer cancel. One combination of them stays the same in every frame. In GeV, with each momentum written as $pc$, the mass of four leptons is
$$ m_{4\ell}^2 = \Big(\sum_{i=1}^{4} E_i\Big)^2 - \Big|\sum_{i=1}^{4} \mathbf{p}_i\Big|^2 , $$ {#eq:prb-mass}
where $E_i$ is the energy of lepton $i$ and $\mathbf{p}_i$ its momentum. The volume on special relativity, R1, shows why this combination does not depend on the frame. Here we use it as a recipe: add the energies, add the momenta as vectors, square, subtract.

::: example ex:prb-one-event (The mass of one event)
Event 1203594102 of run 199319, recorded in 2012, has four muons. What is their mass?

*Estimate.* The event lies in the window from 121 to 130 GeV, so expect a mass near 125 GeV.

*Solve.* The four energies add up to 141.85 GeV. The momenta add up to $(-12.01, 15.87, -63.36)$ GeV. The square of the total energy is $141.85^2 = 20\,121$. The square of the total momentum is $12.01^2 + 15.87^2 + 63.36^2 = 4410$. By @eq:prb-mass, $m_{4\ell} = \sqrt{20\,121 - 4410} = \sqrt{15\,711} = 125.34$ GeV.

*Check.* The files print 125.34 GeV for this event in the column `M`. The total momentum of 66.4 GeV is not zero: whatever decayed was moving, mostly along the beam.
:::

::: figure fig:prb-four-momenta {fig=f6-01-four-momenta width=0.6}
The transverse momenta, $p_x$ and $p_y$ in GeV, of the four muons of @ex:prb-one-event, as arrows numbered 1 to 4. The arrow in the accent is their sum, $(-12.0, 15.9)$ GeV.
:::

@fig:prb-four-momenta shows the four momenta across the beam. They point in all directions, and much of them cancels. The large momentum along $z$, the beam axis, is common at the LHC. The protons collide through their parts, whose momenta along the beam are not equal.

The function `Mass` does the same for any number of leptons:

```go file=examples/F6/fourlep/fourlep.go region=mass
// Lepton is a lepton as the files give it: its type, its energy and the
// three components of its momentum, in GeV.
type Lepton struct {
    PID           int // 11 an electron, 13 a muon, negative for the antiparticle
    E, Px, Py, Pz float64
}

// Mass returns the mass of the leptons together: the square root of the
// square of their total energy less the square of their total momentum.
func Mass(ls ...Lepton) float64 {
    var e, px, py, pz float64
    for _, l := range ls {
        e, px, py, pz = e+l.E, px+l.Px, py+l.Py, pz+l.Pz
    }
    return math.Sqrt(max(e*e-px*px-py*py-pz*pz, 0))
}
```

Its test is a decay with a known answer. A particle of mass 91.19 GeV decays at rest into two back-to-back leptons in a random direction. The test views the pair from 1000 frames, each moving along $z$ at up to $0.99c$. Every energy and momentum changes, but `Mass` gives 91.19 GeV each time, within $10^{-9}$ GeV. On the 278 real events it agrees with the column `M` within 0.01 GeV.

## The density of a function

A computed quantity has a distribution of its own. Suppose $x$ has the density $f_x(x)$, and $y = g(x)$ rises or falls steadily. The values of $x$ in a small interval $\mathrm{d}x$ go to the values of $y$ in an interval $\mathrm{d}y$. The probability in the two intervals is the same: $f_y(y)\,|\mathrm{d}y| = f_x(x)\,|\mathrm{d}x|$. Dividing by $|\mathrm{d}y|$,
$$ f_y(y) = \frac{f_x(x)}{|\mathrm{d}y/\mathrm{d}x|} , \qquad y = g(x) . $$ {#eq:prb-density-change}
Where $g$ stretches the axis, the density thins out. Where it squeezes the axis, the density piles up.

A short example gives the shape of a resonance. Let $\varphi$ be uniform from $-\pi/2$ to $\pi/2$, with the density $1/\pi$. Put $m = M + (\Gamma/2)\tan\varphi$, with two constants $M$ and $\Gamma$. Then $\mathrm{d}m/\mathrm{d}\varphi = (\Gamma/2)(1 + \tan^2\varphi)$. Write $\tan\varphi = 2(m - M)/\Gamma$ and use @eq:prb-density-change:
$$ f(m) = \frac{1/\pi}{(\Gamma/2)\,[1 + 4(m - M)^2/\Gamma^2]} = \frac{\Gamma/(2\pi)}{(m - M)^2 + \Gamma^2/4} . $$ {#eq:prb-breit-wigner}
This is the Breit-Wigner shape of a resonance, the Cauchy distribution of @sec:dis-clt. It peaks at $M$, and it falls to half its peak at $M \pm \Gamma/2$, so $\Gamma$ is its full width at half maximum. Read backwards, the rule turns uniform random numbers into Breit-Wigner ones. That is the inversion method of F5, and the tests below use it.

## The width of the Z peak

The masses of an unstable particle follow @eq:prb-breit-wigner. For the Z boson, $M = 91.1876$ GeV and $\Gamma = 2.4955$ GeV [@navas2024]. The detector adds its own scatter, since every energy and momentum is measured with an error. The spread of a measured value around its true value that the detector causes is its **detector resolution**. Here we take it as a Gaussian of standard deviation $\sigma_\mathrm{det}$.

The CMS files hold 47 events from 80 to 100 GeV. Their standard deviation is 3.35 GeV. That number is pulled up by a few far events, since the Breit-Wigner has heavy tails. Its variance would even be infinite without the window (@sec:dis-clt). So we use the robust standard deviation of @sec:prb-gaussian, which is $\sigma_\mathrm{r} = 2.49$ GeV:

```go file=examples/F6/fourlep/fourlep.go region=robust
// RobustSigma returns 1.4826 times the median of the absolute deviations
// from the median. For a Gaussian it is the standard deviation, and a few
// far values do not move it.
func RobustSigma(x []float64) float64 {
    med := median(x)
    d := make([]float64, len(x))
    for i, v := range x {
        d[i] = math.Abs(v - med)
    }
    return 1.4826 * median(d)
}
```

What resolution gives 2.49 GeV? Widths of a Breit-Wigner do not add in quadrature, because it has no variance to add. So the test simulates. It draws Breit-Wigner masses by inversion, adds a Gaussian scatter, keeps the events from 80 to 100 GeV and takes their robust standard deviation. The natural line by itself gives 1.63 GeV. With $\sigma_\mathrm{det} = 1.5$ GeV it gives 2.47 GeV, close to the data. Adding in quadrature would have given $\sqrt{1.63^2 + 1.5^2} = 2.22$ GeV.

::: figure fig:prb-z-peak {fig=f6-01-z-peak width=1}
The 47 events from 80 to 100 GeV in bins of 2 GeV. The dashed curve is the natural line of the Z, a Breit-Wigner of width 2.4955 GeV, scaled to 47 events. The solid curve is the same line smeared by a Gaussian of 1.5 GeV. The bars follow the smeared line, which is wider and lower than the natural one.
:::

How sure is the 1.5 GeV? Forty-seven events are few. The test draws 4000 sets of 47 smeared events, and their robust standard deviations scatter by 0.45 GeV. So the data give $\sigma_\mathrm{r} = 2.49 \pm 0.45$ GeV, and the resolution lies roughly between 0.9 and 2.1 GeV. That is 1.6 percent of the mass, with a wide margin. The CMS paper of the discovery quotes a resolution of 1 to 2 percent for four leptons [@chatrchyan2012]. @fig:prb-z-peak shows why the resolution matters: the measured peak is lower and wider than the natural one.

## Where it fails

@eq:prb-density-change needs a $g$ that rises or falls steadily. If several values of $x$ give the same $y$, their contributions add. A function of two or more variables, like $m_{4\ell}$ of 16 numbers, has no such short rule. Then we simulate, as the test of the Z peak did.

The estimate of the resolution assumes one Gaussian scatter for all events. Electrons are measured worse than muons, and a lepton that radiates a photon loses energy. That gives a tail on the low side of the peak, which a Gaussian lacks. With 47 events we cannot see such details. The same width near 125 GeV is a guess, since the resolution grows with the energy.

::: check chk:prb-transform
1. Two photons have the energies 60 and 65 GeV and the momenta $(60, 0, 0)$ and $(-65, 0, 0)$ GeV. What is their mass?
2. A variable $x$ is uniform from 0 to 1, and $y = x^2$. What is the density of $y$ at $y = 0.25$?
3. Why does the standard deviation of the Z events overstate the width of the peak?
:::
